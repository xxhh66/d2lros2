#  ubuntu22 使用技巧

## 1. 双系统设置启动项

```bash
sudo gedit /etc/default/grub
# 修改
GRUB_DEFAULT=saved
GRUB_SAVEDEFAULT=true
# 设置
sudo update-grub
sudo grub-set-default 2

# 重启
sudo reboot
```



## 2. 

