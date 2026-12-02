# Prusa 打印机读盘中断与续打检查点验证系统

读取打印作业的 G-code 文件及指令派发日志，回放介质故障后的暂停和恢复过程。通过核对文件身份、字节位置与首条续发指令，定位错文件续打、跳行和重复派发。

**[查看核心源码 · `media_resume_audit.py`](media_resume_audit.py)**

[test_portfolio.py](test_portfolio.py) · [demo.gcode](demo.gcode) · [demo.json](demo.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python media_resume_audit.py demo.gcode demo.json
python -B -m unittest discover -s . -v
```

样例包含故障记录，诊断命令返回 1 表示检出了样例中的异常。

## 验证范围

合成日志中，第 3 个事件因文件摘要不符被拒，换回原文件后从字节偏移 28 的 G1 X5 续发。另以回归用例检出半行恢复和暂停期间派发。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 Prusa-Firmware-Buddy。[来源与对应版本](UPSTREAM.md)
