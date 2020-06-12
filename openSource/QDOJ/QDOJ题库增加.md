题库
http://tk.hustoj.com/

群里下载的压缩文件直接导入即可

也可手动添加

NPM安装

前端修改：

git clone FE

生成 dist

set NODE_ENV=development&&webpack-dev-server&&npm run build:dll

```
export TARGET=http://Your-backend
```

npm run build





/home/devin/ojdev/dist: /app/dist

将文件夹拷贝到服务器的data/dev目录

scp -r dist root@10.100.0.100:/data/dev



http://10.100.0.100/

oj-backend

vloumes增加:主机path:容器path

/data/dev/dist:/app/dist



https://docs.onlinejudge.me/#/onlinejudge/guide/update_fe

https://github.com/QingdaoU/OnlineJudgefe

估计是之前的加密算法有问题（cuteftp 9.0需要注册，但是没有注册码）

sftp，端口22就可以，最后使用winscp(免费的还不错)

ssh



修改为固定IP

找到目录下配置文件进行修改即可，重启生效

cd  /etc/sysconfig/network-scripts/

