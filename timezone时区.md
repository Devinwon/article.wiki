'''  
@Author: Devin  
@Date: 2020-04-18 14:34:59  
@Last Modified by:   Devin  
@Last Modified time: 2020-04-18 14:34:59  
'''
> 将硬件时钟调整为与本地时钟一致, 0 为设置为 UTC 时间  
```timedatectl set-local-rtc 1```

> 设置系统时区为上海  
```timedatectl set-timezone Asia/Shanghai```

> 当前情况状态  
```timedatectl status```



