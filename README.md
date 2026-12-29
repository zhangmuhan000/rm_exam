# ROS 2 命令发布、统计与求和服务实验

## 一、项目简介

本项目基于 ROS 2 Humble 和 Python（ament_python）实现，包含命令发布节点、命令统计节点和求和服务端节点。

## 二、功能说明

### 1. command_pub
- 向 `/command` 话题发布 String 类型消息。
- 每隔 1 秒发布一条指令。
- 指令循环顺序：backup → stop → backup → bad → report。

### 2. command_stat
- 订阅 `/command` 话题。
- backup 指令：后退次数加 1，速度为 -0.2。
- stop 指令：停止次数加 1，速度为 0.0。
- bad 等未知指令：输出提示，不计数。
- report 指令：将累计次数发送给求和服务，并通过异步回调接收结果。

### 3. sum_server
- 提供 `/add_two_ints_srv` 服务。
- 服务类型：`example_interfaces/srv/AddTwoInts`。
- 接收两个整数 a、b，返回它们的和。

## 三、编译方法

```bash
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select rm_exam
source ~/ros2_ws/install/setup.bash
```

## 四、运行方法

需要打开三个终端。

终端一：启动求和服务端

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run rm_exam sum_server
```

终端二：启动命令统计节点

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run rm_exam command_stat
```

终端三：启动命令发布节点

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run rm_exam command_pub
```

## 五、预期运行结果

正常从计数初始值开始接收完整指令时：

第一次 report：
- a = 2
- b = 1
- sum = 3

第二次 report：
- a = 4
- b = 2
- sum = 6

## 六、依赖

- ROS 2 Humble
- rclpy
- std_msgs
- example_interfaces

## 七、AI 辅助说明

本实验在开发和调试过程中使用 AI 辅助进行代码问题排查、错误分析和实验文档整理。本人对节点功能、话题通信、服务请求与响应流程进行了学习、运行和验证，并应能够解释代码逻辑。

