from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, unquote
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
            content_length=int(self.headers.get("Content-Length", 0))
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
    def do_PATCH(self):
        parse_url=urlparse(self.path)
        if parse_url.path.startswith("/api/users/"):
            raw_name=parse_url.path.rstrip("/").split("/")[-1]
            target_name=unquote(raw_name).strip()
            try:
                content_length=int(self.headers.get("Content-Length", 0))
            except ValueError:
                 self.response_msg(400, {"error":"valueError"})
                 return
            if content_length<=0:
                self.response_msg(400, {"error":"invalid content"})
                return
            read_content=self.rfile.read(content_length)
            try:
                decod_content=read_content.decode("utf-8")
            except UnicodeDecodeError:
                self.response_msg(400,{"error":"invalid utf-8"})
                return
            deserialize=jsn_loads(decod_content)
            if isinstance(deserialize, dict):
                keys={"country", "name"}
                
                if not set(deserialize.keys()).issubset(keys) or len(deserialize)==0:
                    self.response_msg(400, {"error": "Provide 'name' or 'country' to update"})
                    return
                if "name" in deserialize:
                    if not isinstance(deserialize["name"], str) or not deserialize["name"].strip():
                        self.response_msg(400, {"error": "Invalid 'name'"})
                        return

                if "country" in deserialize:
                    if not isinstance(deserialize["country"], str) or not deserialize["country"].strip():
                        self.response_msg(400, {"error": "Invalid 'country'"})
                        return

                for user in names:
                    if user["name"].lower() == target_name.lower():
                        if "country" in deserialize:
                            user["country"] = deserialize["country"].strip()

                        if "name" in deserialize:
                            user["name"] = deserialize["name"].strip()
                        self.response_msg(200, user)
                        return

                self.response_msg(404, {"error": "user not found"})
            else:
                self.response_msg(400, {"error": "invalid request body"})
                return     
        else:
            self.response_msg(404, {"error": "wrong address"})
    def do_PUT(self):
        parsse_url=urlparse(self.path)
        if parsse_url.path.startswith("/api/users/"):
            raw_namee=parsse_url.path.rstrip("/").split("/")[-1]
            target_namee=unquote(raw_namee).strip()
            try:
                content_length=int(self.headers.get("Content-Length", 0))
            except ValueError:
                self.response_msg(400, {"error":"value error"})
                return
            if content_length<=0:
                self.response_msg(400, {"error":"invalid content"})
                return
            read_content=self.rfile.read(content_length)
            try:
                decode_content=read_content.decode("utf-8")
            except UnicodeDecodeError:
                self.response_msg(400, {"error":"UnicodeDecodeError"})
                return
            deserialized=jsn_loads(decode_content)
            if not isinstance(deserialized, dict):
                self.response_msg(400, {"error":"inavalid request body"})
                return
            else:
                keyys={"name", "country"}
                if set(deserialized.keys())!= keyys:
                    self.response_msg(400, {"error": "Provide 'name' and 'country' to update"})
                    return
                if "name" in deserialized:
                    if not isinstance(deserialized["name"], str) or not deserialized["name"].strip():
                        self.response_msg(400, {"error":"invalid name"})
                        return
                if "country" in deserialized:
                    if not isinstance(deserialized["country"], str) or not deserialized["country"].strip():
                        self.response_msg(400, {"error":"invalid country"})
                        return
                for users in names:
                    if users["name"].lower()==target_namee.lower():
                        new={
                            "name":deserialized["name"].strip(),
                            "country":deserialized["country"].strip()
                        }
                        names[names.index(users)]=new
                        self.response_msg(200, new)                        
                        return
                self.response_msg(404, {"error":"user not found"})
        else:
            self.response_msg(400, {"error":"wrong address"})
            return
    def do_DELETE(self):
        parse_url=urlparse(self.path)
        if parse_url.path.startswith("/api/users/"):
            raw_name=parse_url.path.rstrip("/").split("/")[-1]
            target_name=unquote(raw_name).strip()
            for users in names:
                if users["name"].lower()== target_name.lower():
                    data=names[names.index(users)]
                    names.remove(data)
                    self.response_msg(200, users)
                    return
            self.response_msg(404, {"error":"user not found"})
        else:
            self.response_msg(400, {"error":"wrong address"})
            return
                                     
server=HTTPServer(("localhost", 8080), myhandler)
print("http://localhost:8080/api/users")
server.serve_forever()
