### 0,下载并安装nginx，于目录/opt/nginx下
---
### 1,  wget 
> wget 时比较慢，可以本地下载后再上传或者考虑换源
---
### 2,  ./configure   (--prefic=/yourpath,如果不指定路径默认安装到/usr/local/)

> 出现错误(原因，缺少依赖库)  
    - C compiler cc is not found  
    - PCRE library ... not found  
> `yum -y install gcc-c++`  
> `yum -y install  pcre-devel`  
> `yum -y install  zlib-devel`  

如上yum安装即可。configure后给出的部分路径

```bash
nginx path prefix: "/usr/local/nginx"
nginx binary file: "/usr/local/nginx/sbin/nginx"
nginx modules path: "/usr/local/nginx/modules"
nginx configuration prefix: "/usr/local/nginx/conf"
nginx configuration file: "/usr/local/nginx/conf/nginx.conf"
nginx pid file: "/usr/local/nginx/logs/nginx.pid"
nginx error log file: "/usr/local/nginx/logs/error.log"
nginx http access log file: "/usr/local/nginx/logs/access.log"
nginx http client request body temporary files: "client_body_temp"
nginx http proxy temporary files: "proxy_temp"
nginx http fastcgi temporary files: "fastcgi_temp"
nginx http uwsgi temporary files: "uwsgi_temp"
nginx http scgi temporary files: "scgi_temp"
```
---
### 3,  make && make install
---
### 4,  基本配置
> 找到/usr/local/nginx/conf/nginx.conf配置文件，根据实际进行修改配置。
> 主要是server下的配置，参考如下：  
```python
location / {
            #路由跳转，不跳转默认指向nginx首页，注意端口的一致性
            proxy_pass  http://127.0.0.1:8000;		 
            root   html;
            index  index.html index.htm;
        }
	
	location /seafhttp {
            rewrite ^/seafhttp(.*)$ $1 break;
            #seafile的端口，根据实际情况设置，默认是8082
            proxy_pass http://127.0.0.1:8082;
            client_max_body_size 0;
            proxy_set_header   X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_connect_timeout  36000s;
            proxy_read_timeout  36000s;
            proxy_send_timeout  36000s;
            send_timeout  36000s;
            proxy_request_buffering off;
        }

	location /media {
            #静态文件路径，根据实际安装路径找到/seafile-server-latest/seahub的位置
	        root  /opt/seafile/seafile-server-latest/seahub;
        }
```
---
### 5，  测试配置
> 找到nginx位置,上文有给出。/usr/local/nginx/sbin  
> 执行`./nginx -t`  
如下则配置OK，测试通过。  
```
[root@MiWiFi-R1D-srv sbin]# ./nginx -t
nginx: the configuration file /usr/local/nginx/conf/nginx.conf syntax is ok
nginx: configuration file /usr/local/nginx/conf/nginx.conf test is successful
```
---
### 6，  加载配置<br>  
- `./nginx -s reload`出现错误如下（找不到对应的PID），需要关联注册
- `/usr/local/nginx/sbin/nginx -c /usr/local/nginx/conf/nginx.conf`再次reload即可（此时已启动Nginx）。
---
### 7，  启动seahub、seafile服务

```python
[root@MiWiFi-R1D-srv seafile-server-latest]# pwd
/opt/seafile/seafile-server-latest
[root@MiWiFi-R1D-srv seafile-server-latest]# ./seafile.sh start
[root@MiWiFi-R1D-srv seafile-server-latest]# ./seahub.sh start
```
---
### 8,  浏览访问http://172.16.1.14/  
- 发现访问不到页面，后面加端口可以访问，说明nginx没有代理。  
- 在centos下执行`curl http://172.16.1.14`返回了页面内容，进一步查看日志也看到了curl成功，http请求失败。  
- 再次检查nginx.conf文件发现可能是端口80没有开启，开启80端口即可。最后成功通过Nginx访问页面如下：

[![Nginx代理后](https://i.postimg.cc/v8zXnbW7/20-04-21-1059-1.png)](https://postimg.cc/vD4WFR2D)  

---
### 9, 后续配置
登入页面后，需要进入系统设置中对SERVICE_URL、FILE_SERVER_ROOT进行修改。  

nginx代理前配置类似：<br>
SERVICE_URL：http://172.16.1.14:8000；<br>
FILE_SERVER_ROOT：http://172.16.1.14:8082；<br>

Ninx代理后可修改为：<br>
SERVICE_URL：http://172.16.1.14:8000；<br>
FILE_SERVER_ROOT：http://172.16.1.14/seafhttp；<br>

如果启用了域名，设置如下：<br>
nginx配置文件中 server_name:www.abc.com；<br>
SERVICE_URL：http://www.abc.com；<br>
FILE_SERVER_ROOT：http://www.abc.com/seafhttp；