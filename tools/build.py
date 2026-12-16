"""用 docs/menu.json 更新 README、封面、Pages 和单文件版。Python 3.8+，无需联网。"""
import base64
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
import zipfile
import hardware

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'docs'
ART = SITE/'assets'
PAGES = 'https://sweeritter.github.io/console/'
esc = html.escape
IMAGE = re.compile(r'!\[([^\]]*)\]\((?:\./)?(?:docs/)?(assets/[a-zA-Z0-9_-]+\.(?:svg|png|jpg|gif|webp))\)',re.I)
MIME = {'.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.gif':'image/gif'}


def read(path):
    return path.read_text(encoding='utf-8-sig')


def write(path,text):
    path.write_bytes(text.encode('utf-8'))


def parse(source,lang="zh"):
    data = json.loads(source.strip() or '{}')
    if isinstance(data,list):
        data={'items':data}
    def visit(raw, at='menu', num=0):
        if num and isinstance(raw,str):
            raw={'label':raw}
        if not isinstance(raw,dict):
            raise ValueError(at+' 需要对象')
        raw=dict(raw)
        id_label=raw.get('label') or raw.get('en',{}).get('label') or raw.get('zh',{}).get('label') or 'Item '+str(num)
        for key in ('label','lcd','caption','md','readLabel'):
            other='en' if lang=='zh' else 'zh'
            base=raw.get(key,raw.get(other,{}).get(key))
            raw[key]=raw.get(lang,{}).get(key,base)
        def string(field, default=''):
            v=raw.get(field) if raw.get(field) is not None else ''
            if not isinstance(v,str): raise ValueError(at+'.'+field+' 需要字符串')
            return v.strip() or default
        label=string('label',('项目 ' if lang=='zh' else 'Item ')+str(num) if num else ('项目' if lang=='zh' else 'Projects'))
        lines=raw.get('lcd') or []
        if isinstance(lines,str): lines=lines.splitlines()
        if not isinstance(lines,list) or len(lines)>2: raise ValueError(at+'.lcd 最多两行')
        for s in [label]+lines:
            if not isinstance(s,str) or not s.isprintable():raise ValueError(at+' 请使用可见文字')
        md=raw.get('md') if raw.get('md') is not None else ''
        if isinstance(md,list): md='\n'.join(md)
        if not isinstance(md,str):raise ValueError(at+'.md 需要文字或逐行数组')
        for _,file in IMAGE.findall(md):
            if not (SITE/file).is_file(): raise FileNotFoundError(at+' 缺少 '+file)
        items=raw.get('items')
        if items is None or items=='':items=[]
        if not isinstance(items,list): raise ValueError(at+'.items 应为数组')
        url=string('url')
        if url and (not num or items or urlsplit(url).scheme not in ['https','http'] or not urlsplit(url).hostname):
            raise ValueError(at+' 请把完整 HTTP(S) 地址放在独立选项内')
        children=[visit(x,at+f'.items[{i}]',i+1) for i,x in enumerate(items)]
        if len(set(c['id'] for c in children))!=len(children): raise ValueError(at+' 同级名称重复，请加不同的 id')
        return dict(label=label,lang=lang,readLabel=string('readLabel','笔记' if lang=='zh' else 'Notes'),id=string('id',id_label),caption=string('caption'),md=md,lcd=lines,items=children,url=url)
    result=visit(data)
    result.update(name=data.get('name','SweerItTer'),intro=data.get(lang,{}).get('intro',data.get('intro','')))
    return data,result


def render(menu,mode):
    en=menu['lang']=='en'
    out=['# '+esc(menu['name'])]
    if menu['intro']:out.append(esc(menu['intro']))
    if mode!='solo':
        url=PAGES+('?lang=en' if en else '')
        if en:
            out.append('[![Play the console](./docs/assets/console-en.svg)]('+url+')')
            out.append('[Play]('+url+') · [中文](./README.md)　<sub>Use the rim to move and the center to select. Notes and language are on the bottom row.</sub>')
        else:
            out.append('[![点击打开掌机](./docs/assets/console.svg)]('+url+')')
            out.append('[打开掌机]('+url+') · [English](./README.en.md)　<sub>圆盘四向移动，中心确认。最后一行是笔记和语言切换。</sub>')
    def md(node):
        def img(match):
            return '' if mode=='solo' else '!['+match[1]+'](./docs/'+match[2]+')'
        s=IMAGE.sub(img,node['md']).strip()
        if s:out.append(s)
    def caption(node):
        return esc(node['label'])+('　'+esc(node['caption']) if node['caption'] and node['caption']!=node['label'] else '')
    def children(node):
        for child in node['items']:
            label=caption(child)
            if child['url']:
                dest=child['url'].replace(' ','%20').replace('(','%28').replace(')','%29')
                out.append('['+label.replace('[',r'\[').replace(']',r'\]')+']('+dest+')')
                continue
            if not child['md'] and not child['items']:
                out.append('- '+label)
                continue
            out.append('<details>\n<summary>'+label+'</summary>')
            md(child)
            children(child)
            out.append('</details>')
    if menu['items']:
        out.append('<details>\n<summary><strong>'+esc(menu['label'])+'</strong>　<sub>'+('Browse projects here' if en else '在这里展开目录')+'</sub></summary>')
        children(menu)
        out.append('</details>')
    md(menu)
    return '\n\n'.join(out)+'\n'


def inline(page):
    def data_file(path):
        data=base64.b64encode(path.read_bytes()).decode('ascii')
        return 'data:'+MIME[path.suffix.lower()]+';base64,'+data
    page=re.sub(r'<link rel="preload" [^>]+>','',page)
    font='data:font/woff2;base64,'+base64.b64encode((ART/'lcd-12.woff2').read_bytes()).decode('ascii')
    license=read(ART/'font-LICENSE.txt').replace('*/','* /')
    style=read(SITE/'style.css').replace('assets/lcd-12.woff2',font)
    page=page.replace('<link rel="stylesheet" href="style.css">','<style>/*'+license+'*/'+style+'</style>')
    page=re.sub(r'(?<=")assets/(shell|portrait)\.svg',lambda m:data_file(ART/(m[1]+'.svg')),page)
    images={'assets/'+f.name:data_file(f) for f in sorted(ART.iterdir())
            if f.suffix.lower() in MIME and f.name not in {'shell.svg','portrait.svg','console.svg','console-en.svg'}}
    license_text=read(SITE/'lib/marked-LICENSE.md').replace('*/','* /')
    for filename in ['lib/marked.umd.js','model.js','markdown.js','system.js']:
        code=read(SITE/filename)
        if filename.startswith('lib/'):
            code='/*\n'+license_text+'\n*/\n'+code.split('//# sourceMappingURL=')[0]
        if filename=='system.js':
            code='window.localArt='+json.dumps(images)+';\n'+code
        page=page.replace('<script src="'+filename+'"></script>', '<script>'+code.replace('</script',r'<\/script')+'\n</script>')
    return page


def main():
    source=read(SITE/'menu.json')
    data,menu=parse(source)
    _,english=parse(source,'en')
    hardware.build(menu,english)
    write(ROOT/'README.en.md',render(english,'github'))
    parts={'NAME':esc(menu['name']),'FONT':json.dumps(hardware.FONT,ensure_ascii=False,separators=(",",":")),
           'DATA':json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')}
    page=re.sub('@@(NAME|FONT|DATA)@@',lambda m:parts[m[1]],read(ROOT/'tools/layout.html.in'))
    offline=inline(page)
    for suffix,mode in [('', 'github'),('-solo','solo')]:
        write(ROOT/('README'+suffix+'.md'),render(menu,mode))
    def version(match):
        digest=hashlib.sha256((SITE/match[2]).read_bytes()).hexdigest()[:10]
        return match[1]+match[2]+'?v='+digest+'"'
    page=re.sub(r'(<(?:script src|link rel="stylesheet" href)=")([a-zA-Z0-9./_-]+)"',version,page)
    write(SITE/'index.html',page)
    with zipfile.ZipFile(ROOT/'SweerItTer-offline.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        item=zipfile.ZipInfo('SweerItTer.html')
        z.writestr(item,offline.encode('utf-8'),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    print('README、封面、站点与离线版已更新。')


if __name__=='__main__':
    main()
