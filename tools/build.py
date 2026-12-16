"""用 docs/menu.json 更新 README、封面、Pages 和单文件版。Python 3.8+，无需联网。"""
import base64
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
PAGES = 'https://sweeritter.github.io/SweerItTer/'
esc = html.escape
IMAGE = re.compile(r'!\[([^\]]*)\]\((?:\./)?(?:docs/)?(assets/[a-zA-Z0-9_-]+\.(?:svg|png|jpg|gif|webp))\)',re.I)
MIME = {'.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.gif':'image/gif'}


def read(path):
    return path.read_text(encoding='utf-8-sig')


def write(path,text):
    path.write_bytes(text.encode('utf-8'))


def parse(source):
    data = json.loads(source.strip() or '{}')
    if isinstance(data,list):
        data={'items':data}
    def visit(raw, at='menu', num=0):
        if num and isinstance(raw,str):
            raw={'label':raw}
        if not isinstance(raw,dict):
            raise ValueError(at+' 需要对象')
        def string(field, default=''):
            v=raw.get(field) if raw.get(field) is not None else ''
            if not isinstance(v,str): raise ValueError(at+'.'+field+' 需要字符串')
            return v.strip() or default
        label=string('label',f'Item {num}' if num else 'Projects')
        lines=raw.get('lcd') or []
        if isinstance(lines,str): lines=lines.splitlines()
        if not isinstance(lines,list) or len(lines)>2: raise ValueError(at+'.lcd 最多两行')
        for s in [label]+lines:
            if not isinstance(s,str) or set(s)-set(hardware.FONT): raise ValueError(at+' 点阵屏请使用 ASCII 字符')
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
        return dict(label=label,id=string('id',label),caption=string('caption'),md=md,lcd=lines,items=children,url=url)
    result=visit(data)
    result.update(name=data.get('name','SweerItTer'),intro=data.get('intro',''))
    return data,result


def render(menu,mode):
    out=['# '+esc(menu['name'])]
    if menu['intro']:out.append(esc(menu['intro']))
    if mode=='pages':
        out.extend(['[![打开掌机](./docs/assets/console.svg)]('+PAGES+')','点圆盘边缘移动，点中心确认，长按中心打开菜单。'])
    def md(node):
        def img(match):
            return '' if mode=='solo' else '!['+match[1]+'](./docs/'+match[2]+')'
        s=IMAGE.sub(img,node['md']).strip()
        if s:out.append(s)
    def caption(node):
        return esc(node['label'])+('　'+esc(node['caption']) if node['caption'] else '')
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
        im='<br>\n<img src="./docs/assets/console.svg" width="100%" alt="点阵掌机和项目目录">' if mode=='github' else ''
        out.append('<details>\n<summary><strong>'+esc(menu['label'])+'</strong>　<sub>点此展开目录</sub>'+im+'</summary>')
        children(menu)
        out.append('</details>')
    if mode=='github':
        out.append('[获取离线掌机](./SweerItTer-offline.zip)　<sub>解压后用浏览器打开，即可操作圆盘。</sub>')
    md(menu)
    return '\n\n'.join(out)+'\n'


def inline(page):
    def data_file(path):
        data=base64.b64encode(path.read_bytes()).decode('ascii')
        return 'data:'+MIME[path.suffix.lower()]+';base64,'+data
    page=page.replace('<link rel="stylesheet" href="style.css">','<style>'+read(SITE/'style.css')+'</style>')
    page=re.sub(r'(?<=")assets/(shell|portrait)\.svg',lambda m:data_file(ART/(m[1]+'.svg')),page)
    images={'assets/'+f.name:data_file(f) for f in sorted(ART.iterdir())
            if f.suffix.lower() in MIME and f.name not in {'shell.svg','portrait.svg','console.svg'}}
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
    data,menu=parse(read(SITE/'menu.json'))
    hardware.build(menu)
    parts={'NAME':esc(menu['name']),'INTRO':esc(menu['intro']),'FONT':json.dumps(hardware.FONT),
           'DATA':json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')}
    page=re.sub('@@(NAME|INTRO|FONT|DATA)@@',lambda m:parts[m[1]],read(ROOT/'tools/layout.html.in'))
    offline=inline(page)
    for suffix,mode in [('', 'github'),('-pages','pages'),('-solo','solo')]:
        write(ROOT/('README'+suffix+'.md'),render(menu,mode))
    write(SITE/'index.html',page)
    with zipfile.ZipFile(ROOT/'SweerItTer-offline.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        z.writestr('SweerItTer.html',offline.encode('utf-8'))
    print('README、封面、站点与离线版已更新。')


if __name__=='__main__':
    main()
