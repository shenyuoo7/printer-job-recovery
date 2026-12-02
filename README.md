# Prusa 打印机读盘中断与续打检查点验证系统

读取打印作业的 G-code 文件及指令派发日志，回放介质故障后的暂停和恢复过程。通过核对文件身份、字节位置与首条续发指令，定位错文件续打、跳行和重复派发。

## 检查续打后的第一条指令

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/printer-job-recovery
python media_resume_audit.py demo.gcode demo.json
python -B -m unittest discover -s . -v
```

合成日志中，第 3 个事件因文件摘要不符被拒，换回原文件后从字节偏移 28 的 G1 X5 续发。另以回归用例检出半行恢复和暂停期间派发。

## 实现与文档

- [查看核心源码 · media_resume_audit.py](project-extensions/printer-job-recovery/media_resume_audit.py)
- [打印机固件](src) · [硬件与协议库](lib) · [固件测试](tests)
- [接口、输入格式与示例](project-extensions/printer-job-recovery/IMPLEMENTATION.md)

## 开源组件与许可

Prusa Firmware Buddy 提供打印机固件与作业控制。 [Prusa Firmware Buddy 固定版本](https://github.com/prusa3d/Prusa-Firmware-Buddy/tree/b1043d68be188ad27ea72a14e160140e30e589f0) · [构建文档](README.upstream.md) · [许可说明](LICENSE.md)
