### 0,下载并安装nginx，于目录/opt/nginx下
---
### 1,  wget 
> wget 时比较慢，可以本地下载后再上传或者考虑换源
---
### 2,  ./configure

> 出现错误，<br>
　[ ] C compiler cc is not found
　[ ] PCRE library ... not found，
　
> `yum -y install gcc-c++`
> `yum -y install  pcre-devel`
> `yum -y install  zlib-devel`
如上yum安装即可。configure后给出的部分路径

```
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
```
location / {
            #注意端口的一致性
            proxy_pass  http://127.0.0.1:8000;		 
            root   html;
            index  index.html index.htm;
        }
	
	location /seafhttp {
           # rewrite ^/seafhttp(.*)$ $1 break;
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
- `/usr/local/nginx/sbin/nginx -c /usr/local/nginx/conf/nginx.conf`再次reload即可。
---
### 7，  启动服务

```
[root@MiWiFi-R1D-srv seafile-server-latest]# pwd
/opt/seafile/seafile-server-latest
[root@MiWiFi-R1D-srv seafile-server-latest]# ./seafile.sh start
[root@MiWiFi-R1D-srv seafile-server-latest]# ./seahub.sh start
```
---
### 8,  浏览访问http://172.16.1.14:8000/
[![20-04-18-1705-1.png](https://i.postimg.cc/7ZthspZp/20-04-18-1705-1.png)](https://postimg.cc/RWfvqpfR)

