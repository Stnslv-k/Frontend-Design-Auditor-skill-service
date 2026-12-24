import asyncio,sys,os
from pathlib import Path
from unittest.mock import patch, AsyncMock
import app,httpx
from playwright.async_api import BrowserType
async def test():
    for url in ['http://localhost','http://127.0.0.1','http://169.254.169.254','file:///etc/hosts','https://10.0.0.1']:
        try: await app.resolve(url)
        except (ValueError,OSError): continue
        raise AssertionError(url)
    async def resolve(url): return 'example.org','127.0.0.1'
    async def stub(request):
        if request.url.path == '/redirect':
            return httpx.Response(302,headers={'location':'/final'})
        if request.url.path == '/style.css':
            return httpx.Response(200,headers={'content-type':'text/css'},text='body{min-width:1000px}')
        return httpx.Response(200,headers={'content-type':'text/html; charset=utf-8'},text="""<html lang="en"><title>Test</title>
            <link rel="stylesheet" href="style.css">
            <style>body{background:linear-gradient(120deg,#7c3aed,#4338ca);text-align:center}
            p{font-size:10px;color:#aaa}</style>
            <h1>Elevate your wellness journey</h1><p>Test</p><button></button>
            <main><div><h2>✨ Book</h2></div><div><h2>🚀 Results</h2></div><div><h2>💎 Help</h2></div></main></html>""")
    original=httpx.AsyncClient
    def mock_client(**kwargs): return original(transport=httpx.MockTransport(stub),**kwargs)
    launch=BrowserType.launch
    async def test_launch(self,**kw):
        try:
            return await launch(self,executable_path=os.getenv("TEST_BROWSER"),**kw)
        except Exception:
            import traceback
            traceback.print_exc()
            raise
    async with original(transport=httpx.ASGITransport(app=app.app),base_url='http://localhost:8787') as c:
        assert (await c.get('/')).status_code==200
        assert (await c.post('/audit',json={'url':'http://localhost'})).status_code==400
        with patch.object(app,'resolve',resolve),patch.object(httpx,'AsyncClient',mock_client),patch.object(BrowserType,'launch',test_launch):
            response=await c.post('/audit',json={'url':'https://example.org'})
            assert response.status_code == 200, response.json().get('detail')
            rows=response.json()['rows']
            print([(r['width'],r['overflow'],len(r['issues'])) for r in rows])
            assert len(rows)==4 and rows[0]['overflow']>=610 and rows[1]['overflow']==0 and rows[0]['issues']
            for row in rows:
                assert {'Repeated layout','Headline','Visual identity'} <= {s['topic'] for s in row['design']['signals']}
                assert 'ai-color-palette' in row['design']['rules'], row['design']
                assert {'19','30a'} <= row['design']['hallmark'].keys(), row['design']
                assert '20' not in row['design']['hallmark']
            assert (await c.post('/audit',json={'url':'https://example.org/redirect'})).status_code==502
        fake = AsyncMock(return_value=[{'width':390,'image':'abc','address':'private-path',
            'design':{'hallmark':{'19':{'evidence':'private-copy'}}}}])
        post = AsyncMock(return_value=httpx.Response(200,request=httpx.Request('POST','https://mock.invalid'),
            json={'choices':[{'message':{'content':'ok'}}]}))
        with patch.object(app,'resolve',resolve), patch.object(app,'collect',fake), \
             patch.multiple(app,ai_url='https://mock.invalid',model='mock'):
            send = c.post
            with patch.object(httpx.AsyncClient,'post',post):
                params = {'url':'https://example.org'}
                for extra in [{},{'ai':False},{'ai':'false'},{'ai':1}]:
                    assert (await send('/audit',json=params|extra)).status_code==200
                post.assert_not_called()
                params['ai']=True
                assert (await send('/audit',json=params)).json()['ai']=='ok'
                assert 'private-path' not in str(post.call_args) and 'in English' in str(post.call_args)
                assert 'private-copy' not in str(post.call_args) and 'hallmark' in str(post.call_args)
                post.side_effect=httpx.ReadTimeout('secret')
                result=(await send('/audit',json=params)).json()
                assert result['rows'] and result['ai'].startswith('AI analysis is unavailable.') and 'secret' not in result['ai']
asyncio.run(test())
