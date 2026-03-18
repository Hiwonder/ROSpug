# ROSPug

[English](README.md) | 中文

## 产品概述

### 关于 ROSPug

你是否曾梦想过拥有一只能够行走、奔跑并像真实宠物一样感知世界的四足机器狗？ROSPug 是一款基于 ROS 框架开发的开源四足机器人平台，旨在将精彩的足式机器人世界带入开发者、研究人员和爱好者的生活。

ROSPug 不仅仅是一个机器人——它是一个融合了机械设计、运动控制、计算机视觉和人工智能的综合性研究教育平台。ROSPug 以可爱的巴哥犬为灵感，外观紧凑可爱，同时具备强大的性能。无论你是机器人爱好者、学习 ROS 的学生，还是研究足式运动的研究人员，ROSPug 都为你提供了进入足式机器人世界的理想起点。

借助 ROSPug，你可以探索机器人技术的前沿：从基础运动控制和步态算法，到先进的 AI 视觉感知和自主导航。完全开源的架构让你能够深入了解系统的每个方面，并根据需要进行定制。

### 核心：专为四足机器人设计的软硬件系统

ROSPug 的架构经过精心设计，将视觉、控制和计算分离，以实现最佳性能和灵活性。

**12自由度四足结构**：ROSPug 采用精密的 12 自由度机械设计，每条腿配备 3 个舵机（髋关节、大腿和小腿）。这种并联腿部结构能够实现稳定的行走、奔跑和各种动态运动。

**先进步态算法**：机器人支持多种步态模式，包括 Trot（小跑）、Amble（慢跑）和 Walk（行走）——每种步态都针对不同的速度和地形进行了优化。步态参数可完全配置，让你能够尝试各种运动策略。

**集成传感器套件**：ROSPug 配备了 IMU（惯性测量单元）用于姿态检测，摄像头用于视觉感知，并支持激光雷达传感器用于导航和建图应用。

**Gazebo 仿真支持**：在部署到真实硬件之前，你可以在 Gazebo 仿真环境中测试和验证你的算法。提供了完整的机器人模型和控制器插件。

### 软件栈：专为开发者打造的开源生态

ROSPug 运行在 ROS（机器人操作系统）框架上，提供完整的软件开发生态。

**全面 ROS 集成**：所有机器人功能都开发为 ROS 节点和包。你可以利用丰富的 ROS 工具链进行开发、调试、可视化和仿真。

**综合应用套件**：ROSPug 包含开箱即用的应用，包括：
- **计算机视觉**：人脸检测、手势识别、颜色检测、AprilTag 检测、物体追踪
- **自主能力**：自主平衡、视觉巡逻、自主导航
- **机器学习**：集成 MediaPipe 进行手部姿态估计，集成 YOLO 进行目标检测
- **SLAM 与导航**：支持 GMapping、AMCL 和激光里程计

**可扩展架构**：模块化设计允许轻松添加新的传感器、算法和应用程序。SDK 为定制开发提供清晰的接口。

### 扩展性与学习：你的创新画布

ROSPug 被设计为一个拥有无限可能的平台。

**灵活扩展**：系统支持各种外部传感器和模块，包括超声波传感器、力矩传感器和额外摄像头。这使得语音交互、力反馈控制等高级应用成为可能。

**综合教程**：详细的学习材料和示例代码涵盖从基础运动控制到高级 AI 应用开发的主题，帮助你快速从初学者成长为专家。

**社区驱动**：作为完全开源的项目，ROSPug 受益于社区贡献。分享你的项目，向他人学习，共同推动四足机器人技术的发展。

## 示例视频

*视频创作中...*

### 主要教程
- **ROSPug 四足机器人完整概述**：[观看]()
- **ROSPug 入门指南**：[观看]()

### 特色演示
- **ROSPug 自主平衡演示**：[观看]()
- **基于视觉的物体追踪**：[观看]()
- **SLAM 导航演示**：[观看]()

## 官方资源

### 幻尔科技官方

- **官方网站**: [https://www.hiwonder.com/](https://www.hiwonder.com/)
- **产品页面**: [https://www.hiwonder.com/products/jetarm](https://www.hiwonder.com/products/jetarm)
- **官方文档**: [https://docs.hiwonder.com/projects/JetArm/en/latest/](https://docs.hiwonder.com/projects/JetArm/en/latest/)
- **技术支持**: support@hiwonder.com

## 快速开始

### 安装

1. 将仓库克隆到你的 ROS 工作空间：
```bash
cd ~/catkin_ws/src
git clone https://github.com/hiwonder/ROSPug.git
```

2. 安装依赖：
```bash
cd ~/catkin_ws
rosdep install --from-paths src --ignore-src -r -y
```

3. 编译包：
```bash
catkin_make
source devel/setup.bash
```

4. 启动机器人：
```bash
# 启动驱动和Bringup
roslaunch pug_bringup base.launch

# 启动应用程序
roslaunch pug_app hand_gesture.launch
```

### 仿真

在 Gazebo 中启动进行测试：
```bash
roslaunch pug_description gazebo.launch
```

## 社区与支持

- **GitHub Issues**: 报告问题和建议功能
- **邮箱支持**: support@hiwonder.com
- **文档**: 全面的指南和教程

## 许可证

本项目开源，仅供教育和研究使用。

---

**Hiwonder** - 赋能机器人教育创新
