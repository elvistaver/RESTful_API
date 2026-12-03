from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

def users_data():
    users=[{"name":"Tavershima", "country":"Nigeria"},
    {"name":"Elvis", "country":"Nigeria"},
    {"name":"James", "country":"Nigeria"},
    {"name":"Alice", "country":"usa"}]
    return users
names=users_data()
def jsn_data(data):
    convert= json.dumps(data, indent=4)
    return convert

def jsn_loads(data):
    try:
        convertt= json.loads(data)
        return convertt
    except json.JSONDecodeError:
        print("error loading json")
        return None


def match_users(country):
    result=[]
    for user in names:
        if country == user["country"]:
            result.append(user)
    return result
def is_valid(data):
    if not isinstance(data, dict):
        return False
    if  "name" not in data or "country" not in data:
        return False
    if not isinstance(data["name"], str) or not isinstance(data["country"], str):
        return False
    if data["name"].strip()!="" and data["country"].strip()!="":
        return True
    else:
        return False
    
class myhandler(BaseHTTPRequestHandler):

    def response_msg(self,status, data):
        serialized=jsn_data(data)
        encoded_byte=serialized.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(encoded_byte)


    def do_GET(self):
        parsed_url=urlparse(self.path)
        if self.path=="/api/users":
            self.response_msg(200,names)

        elif parsed_url.path=="/api/users":
            parse_data= parse_qs(parsed_url.query, keep_blank_values=True)
            unpack=parse_data.get( "country", [""])[0].strip()
            if "country" not in parse_data or unpack=="":
                err={"Error":"empty or missing data"}
                self.response_msg(400, err)
                
            else:
                extract=match_users(unpack)
                self.response_msg(200, extract)
        else:
            errr={"Error": "page not found"}
            self.response_msg(404, errr)
    def do_POST(self):
        if self.path=="/api/users":
            content_length=int(self.headers["Content-Length"])
            content=self.rfile.read(content_length)
            decoded=content.decode("utf-8")
            serialize=jsn_loads(decoded)
            if serialize == None:
                errrr={"error":"faild decoding json"}
                self.response_msg(400, errrr)
            else:
                if is_valid(serialize):
                    names.append(serialize)
                    self.response_msg(201, names)
                else:
                    errr={"error":"empty field or missing field"}
                    self.response_msg(400, errr)
        else:
            msg={"Error":"wrong address"}
            self.response_msg(400, msg)
   


server=HTTPServer(("localhost", 8080), myhandler)
print("http://localhost:8080/api/users")
server.serve_forever()