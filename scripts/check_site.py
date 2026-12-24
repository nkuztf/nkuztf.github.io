"""Validate current HTML pages, local assets and section anchors."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.ids=set(); self.links=[]; self.title=False; self.viewport=False
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, 'Duplicate id'
            self.ids.add(attrs['id'])
        if tag=='title': self.title=True
        if tag=='meta' and attrs.get('name')=='viewport': self.viewport=True
        for attribute in ('href','src'):
            if attribute in attrs: self.links.append(attrs[attribute])
        if tag=='img': assert attrs.get('alt'), 'Images require alt text'

def main():
    pages=[p for p in ROOT.rglob('*.html') if 'archive' not in p.relative_to(ROOT).parts]
    docs={p:Document(p.read_text()) for p in pages}
    for p,doc in docs.items():
        assert doc.title and doc.viewport, f'Missing metadata: {p}'
        for link in doc.links:
            u=urlsplit(link)
            if u.scheme or u.netloc: continue
            target=(ROOT/unquote(u.path).lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)).resolve() if u.path else p
            if target.is_dir(): target=target/'index.html'
            assert target.exists(),f'Broken local link: {p.name}: {link}'
            if u.fragment and target.suffix=='.html':
                assert unquote(u.fragment) in docs[target].ids,f'Broken fragment: {link}'
    downloads = [urlsplit(link).path for link in docs[ROOT / 'index.html'].links
                 if urlsplit(link).path.lower().endswith('.pdf')]
    assert downloads == ['assets/resume.pdf'], 'Homepage must link to one public CV'
    assert list((ROOT / 'assets').glob('resume*.pdf')) == [ROOT / 'assets/resume.pdf'], 'Remove old CV variants'
    cl=(ROOT/'research/continual-learning.html').read_text()
    vm=(ROOT/'research/video-matting.html').read_text()
    home = (ROOT/'index.html').read_text()
    assert '<title>Ting-Feng Zhao@NKU</title>' in home
    assert 'mailto:ztf@mail.nankai.edu.cn' in home
    assert 'assets/ting-feng-zhao.jpg' in home
    assert 'ongoing' in cl.lower() and 'before and after' in cl.lower()
    assert 'backward transfer (BWT)' in cl
    assert 'id="examples"' in cl and 'id="examples"' in vm
    for current in [home, cl, vm]:
        assert 'assets/language.js' in current and 'lang="zh-CN"' in current
        assert '2112529@mail' not in current
    assert (ROOT/'assets/language.js').exists()
    assert 'Under review' in vm and '<table' not in vm
    assert vm.count('<figure class="comparison"') == 3
    assert 'matting/guided.jpg' in vm and 'matting/unguided.jpg' in vm
    assert 'id="composites"' in vm and 'class="palette"' in vm
    assert 'class="sources"' in cl and 'Flickr30k' in cl
    assert not (ROOT/'CNAME').exists(), 'Unexpected custom domain'
    print(f'Validated {len(docs)} current HTML pages, metadata, assets and anchors.')
if __name__=='__main__':main()
