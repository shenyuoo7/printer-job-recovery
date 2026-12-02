# Prusa 打印机读盘中断与续打检查点验证系统

读取打印作业的 G-code 文件及指令派发日志，回放介质故障后的暂停和恢复过程。通过核对文件身份、字节位置与首条续发指令，定位错文件续打、跳行和重复派发。

## 系统源码

系统采用 [Prusa-Firmware-Buddy](https://github.com/prusa3d/Prusa-Firmware-Buddy/tree/b1043d68be188ad27ea72a14e160140e30e589f0) 的源码快照，点击下列目录或文件即可查看实现。

- [打印机固件](src)
- [硬件与协议库](lib)
- [固件测试](tests)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `media_resume_audit.py`](project-extensions/printer-job-recovery/media_resume_audit.py)**

[扩展说明、输入样例及运行步骤](project-extensions/printer-job-recovery/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/printer-job-recovery`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

