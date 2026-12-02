import hashlib
import json
import sys
import zipfile
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'assistant_api'))
from integration_packages import install, validate, retrieval, generation


def archive(tmp, name='example', bad=False, traversal=False):
    files = {'docs/a.md': b'Example', 'prompt.md': b'Answer', 'profiles/a.json': json.dumps(dict(mode='example', collection='example_kb', data_dir='../docs', prompt_file='../prompt.md', top_k=3,max_tokens=100,max_query_length=1000,rate_limit_per_minute=5,temperature=0,cache_enabled=False,log_content=False,model='gpt-4o-mini')).encode()}
    m = dict(format_version=1,package_id=name,package_version='1.0.0',retrieval_profiles='profiles',generation_profiles=None,files={k:hashlib.sha256(v).hexdigest() for k,v in files.items()})
    path=tmp / (name+'.zip')
    with zipfile.ZipFile(path,'w') as z:
        for k,v in files.items(): z.writestr(k,v)
        z.writestr('manifest.json',json.dumps(m))
        if bad: z.writestr('extra.txt','bad')
        if traversal: z.writestr('../escape','bad')
    return path


def test_empty(tmp_path):
    assert retrieval(tmp_path,{}) == {}
    assert generation(tmp_path,{}) == {}


def test_install(tmp_path):
    root=tmp_path/'packages'
    a=archive(tmp_path)
    p=install(a,root)
    assert validate(p)['package_id']=='example'
    assert 'example' in retrieval(root,{})
    with pytest.raises(ValueError): install(a,root)
    with pytest.raises(ValueError): install(archive(tmp_path,'second'),root)
    (p/'prompt.md').write_text('changed')
    with pytest.raises(ValueError): validate(p)


@pytest.mark.parametrize('bad,traversal',[(True,False),(False,True)])
def test_reject(tmp_path,bad,traversal):
    with pytest.raises(ValueError): install(archive(tmp_path,bad=bad,traversal=traversal),tmp_path/'packages')
    assert not list((tmp_path/'packages').iterdir())


def test_install_permissions(tmp_path):
    import os
    import stat
    if os.name == 'nt':
        import subprocess
        # Verify the installer invokes ACL reset on the published payload.
        from unittest.mock import patch
        with patch('integration_packages.subprocess.run', wraps=subprocess.run) as run:
            p = install(archive(tmp_path), tmp_path / 'packages')
            run.assert_called_once_with(['icacls', str(p), '/reset', '/T', '/Q'],
                                        check=True, capture_output=True)
        assert validate(p)['package_id'] == 'example'
    else:
        previous = os.umask(0o077)
        try:
            p = install(archive(tmp_path), tmp_path / 'packages')
        finally:
            os.umask(previous)
        for path in [p, *p.rglob('*')]:
            assert stat.S_IMODE(path.stat().st_mode) == (0o755 if path.is_dir() else 0o644)
