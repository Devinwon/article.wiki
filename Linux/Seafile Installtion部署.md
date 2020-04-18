```
# @Author: Devin
# @Date: 2020-04-18 14:44:03
# @Last Modified by:   Devin
# @Last Modified time: 2020-04-18 14:44:03  
```

### 运行环境
> CentOS 7

### seafile版本
> seafile 7.0.5(stable)

### 依赖环境
`yum install python python-setuptools MySQL-python python-urllib3 python-ldap -y`

### 安装步骤
1. 下载安装包
`wget http://seafile-downloads.oss-cn-shanghai.aliyuncs.com/seafile-server_7.0.5_x86-64.tar.gz`

2. 解压
`
tar -xvf seafile-server_7.0.5_x86-64.tar.gz
`

为了之后的操作与本文一致，请保证此时你的目录如下：
```
[root@MiWiFi-R1D-srv seafile]# pwd
/opt/seafile
[root@MiWiFi-R1D-srv seafile]# tree -L 2
.
├── installed
│   └── seafile-server_7.0.5_x86-64.tar.gz
└── seafile-server-7.0.5
    ├── check_init_admin.py
    ├── reset-admin.sh
    ├── runtime
    ├── seaf-fsck.sh
    ├── seaf-fuse.sh
    ├── seaf-gc.sh
    ├── seafile
    ├── seafile.sh
    ├── seahub
    ├── seahub.sh
    ├── setup-seafile-mysql.py
    ├── setup-seafile-mysql.sh
    ├── setup-seafile.sh
    ├── sql
    └── upgrade

7 directories, 11 files
```
> tips:跟seafile 相关的配置文件都可以放在 /opt/seafile/conf 目录下，便于集中管理.后续升级时,你只需要解压最新的安装包到 /opt/seafile 目录下.

3. 运行安装脚本,
- 执行脚本 
`./setup-seafile-mysql.sh`
- 并根据提示进行操作
```
What is the name of the server? It will be displayed on the client.
3 - 15 letters or digits
[ server name ] SG_Disk
```
```
What is the ip or domain of the server?
For example: www.mycompany.com, 192.168.1.101
[ This server's ip or domain ] 172.16.1.14

```
```
Where do you want to put your seafile data?
Please use a volume with enough free space
[ default "/opt/seafile/seafile-data" ]

```

```
Which port do you want to use for the seafile fileserver?
[ default "8082" ]


```
```

-------------------------------------------------------
Please choose a way to initialize seafile databases:
-------------------------------------------------------
[1] Create new ccnet/seafile/seahub databases
[2] Use existing ccnet/seafile/seahub databases
```
- 这里我选择了2，使用另外一台机上已有的数据库
- 选择1或者数据库与应用服务在同一台机子上类似，根据提示机型选择即可。

```
What is the host of mysql server?
[ default "localhost" ]172.16.1.15
```
> 由于我选择了2，这里需要提供mysql数据库服务器地址，

```
From which hosts could the mysql account be used?
[ default "%" ]
```
> 默认任意都可以

```
What is the port of mysql server?
[ default "3306" ]
```
> 默认3306端口，需要可以自行修改，但注意要与你的数据库保持一致，否则连不上

```
Which mysql user to use for seafile?
[ mysql user for seafile ]
```
- seafile使用哪个用户来连接mysql,这里不能使用root用户
- 可自行在数据库上新建一个用户,如devin
- 新建后进行测试连接，成功才可。
- 测试连接不成功的话，需要以root用户登录并执行下操作
```
use mysql;
update user set host = '%' where user = 'devin';
FLUSH PRIVILEGES;
```




