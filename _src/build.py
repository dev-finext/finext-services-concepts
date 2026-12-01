# Builds ../index.html (served by GitHub Pages) from template.html + img/*.jpg (embedded as base64).
import base64, pathlib
here = pathlib.Path(__file__).parent
t = (here / 'template.html').read_text(encoding='utf-8')
vars_ = '\n'.join('--g-%s:url(data:image/jpeg;base64,%s);' % (k, base64.b64encode((here / 'img' / (k + '.jpg')).read_bytes()).decode())
                  for k in ('platform', 'commerce', 'ai', 'maint'))
out = t.replace('/*IMGVARS*/', vars_)
assert '/*IMGVARS*/' not in out
(here.parent / 'index.html').write_text(out, encoding='utf-8')
print('index.html', len(out))
