import http.server,socketserver,webbrowser,os,sys,threading
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript','.wasm':'application/wasm','.json':'application/json','.html':'text/html; charset=utf-8','.css':'text/css'}
    def log_message(self,*a):pass
socketserver.TCPServer.allow_reuse_address=True
for port in range(8000,8020):
    try:s=socketserver.TCPServer(('127.0.0.1',port),H);break
    except OSError:continue
print(f"Cours disponible sur http://localhost:{port}  (fermez cette fenetre pour arreter)")
threading.Timer(1,lambda:webbrowser.open(f'http://localhost:{port}/index.html')).start()
s.serve_forever()
