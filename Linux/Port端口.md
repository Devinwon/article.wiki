> 查看所有端口
### `firewall-cmd --list-ports`

> 查看端口是否开启
### `firewall-cmd --query-port=80/tcp`

> 永久开启（80）端口
### `firewall-cmd --zone=public --add-port=80/tcp --permanent`

> 删除指定端口
### `firewall-cmd --zone=public --remove-port=80/tcp --permanent`


> 重启防火墙（使之生效）
### `firewall-cmd --reload`

> 关闭防火墙（服务器下建议开启）
### `systemctl stop firewalld.service`

> 禁止防火墙开机启动
### `systemctl disable firewalld.service`

### “防火墙开启后，需要重启使操作生效”

状态查看
firewall-cmd --state