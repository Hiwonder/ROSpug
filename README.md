# ROSPug

English | [中文](README_cn.md)

## Product Overview

### About ROSPug

Have you ever dreamed of owning a four-legged robot companion that can walk, run, and see the world just like a real pet? ROSPug is an open-source quadruped robot platform built on the ROS framework, designed to bring the fascinating world of legged robotics to developers, researchers, and hobbyists alike.

ROSPug is more than just a robot — it is a comprehensive research and education platform that combines mechanical design, motion control, computer vision, and artificial intelligence. Inspired by the adorable Pug dog, ROSPug features a compact and charming appearance while delivering powerful performance. Whether you're a robotics enthusiast, a student learning ROS, or a researcher exploring quadruped locomotion, ROSPug provides an ideal starting point for your journey into the world of legged robots.

With ROSPug, you can explore the frontiers of robotics: from basic motion control and gait algorithms to advanced AI-powered visual perception and autonomous navigation. The fully open-source architecture allows you to understand every aspect of the system and customize it according to your needs.

### The Core: A Hardware-Software System Engineered for Quadruped Robotics

ROSPug's architecture is thoughtfully designed, separating vision, control, and computation for optimal performance and flexibility.

**12-DOF Quadruped Structure**: ROSPug features a sophisticated 12-degree-of-freedom mechanical design, with each leg equipped with 3 servo motors (hip joint, thigh, and calf). This parallel leg structure enables stable walking, running, and various dynamic movements.

**Advanced Gait Algorithms**: The robot supports multiple gait patterns including Trot, Amble, and Walk — each optimized for different speeds and terrains. The gait parameters are fully configurable, allowing you to experiment with various locomotion strategies.

**Integrated Sensor Suite**: ROSPug comes equipped with an IMU (Inertial Measurement Unit) for attitude detection, camera for visual perception, and support for LiDAR sensors for navigation and mapping applications.

**Gazebo Simulation Ready**: Before deploying on real hardware, you can test and validate your algorithms in the Gazebo simulation environment. The complete robot model and controller plugins are provided.

### The Software Stack: An Open Ecosystem Built for Developers

ROSPug runs on the ROS (Robot Operating System) framework, providing a complete software development ecosystem.

**Full ROS Integration**: All robot functionalities are developed as ROS nodes and packages. You can leverage the rich ROS toolchain for development, debugging, visualization, and simulation.

**Comprehensive Application Suite**: ROSPug includes ready-to-use applications for:
- **Computer Vision**: Face detection, hand gesture recognition, color detection, AprilTag detection, object tracking
- **Autonomous Capabilities**: Self-balancing, visual patrol, autonomous navigation
- **Machine Learning**: Integration with MediaPipe for hand pose estimation, YOLO for object detection
- **SLAM & Navigation**: Support for GMapping, AMCL, and laser-based odometry

**Extensible Architecture**: The modular design allows easy addition of new sensors, algorithms, and applications. The SDK provides clean interfaces for custom development.

### Extensibility & Learning: Your Canvas for Creativity

ROSPug is designed as a platform of infinite possibilities.

**Flexible Expansion**: The system supports various external sensors and modules including ultrasonic sensors, force-torque sensors, and additional cameras. This enables advanced applications like voice interaction and force-feedback control.

**Comprehensive Tutorials**: Detailed learning materials and example code cover topics from basic motion control to advanced AI application development, helping you progress quickly from beginner to expert.

**Community Driven**: Being fully open-source, ROSPug benefits from community contributions. Share your projects, learn from others, and be part of the quadruped robotics revolution.

## Demo Videos

*Videos coming soon...*

### Main Tutorials
- **ROSPug Quadruped Robot: Complete Overview**: [Watch]()
- **Getting Started with ROSPug**: [Watch]()

### Featured Demonstrations
- **ROSPug Self-Balancing Demo**: [Watch]()
- **Vision-Based Object Tracking**: [Watch]()
- **SLAM Navigation Demo**: [Watch]()

## Official Resources

### Official Hiwonder

- **Official Website**: [https://www.hiwonder.com/](https://www.hiwonder.com/)
- **Product Page**: [https://www.hiwonder.com/products/jetarm](https://www.hiwonder.com/products/jetarm)
- **Official Documentation**: [https://docs.hiwonder.com/projects/JetArm/en/latest/](https://docs.hiwonder.com/projects/JetArm/en/latest/)
- **Technical Support**: support@hiwonder.com

## Getting Started

### Installation

1. Clone the repository to your ROS workspace:
```bash
cd ~/catkin_ws/src
git clone https://github.com/hiwonder/ROSPug.git
```

2. Install dependencies:
```bash
cd ~/catkin_ws
rosdep install --from-paths src --ignore-src -r -y
```

3. Build the packages:
```bash
catkin_make
source devel/setup.bash
```

4. Launch the robot:
```bash
# Launch driver and bringup
roslaunch pug_bringup base.launch

# Launch applications
roslaunch pug_app hand_gesture.launch
```

### Simulation

Launch in Gazebo for testing:
```bash
roslaunch pug_description gazebo.launch
```

## Community & Support

- **GitHub Issues**: Report bugs and request features
- **Email Support**: support@hiwonder.com
- **Documentation**: Comprehensive guides and tutorials

## License

This project is open-source and available for educational and research purposes.

---

**Hiwonder** - Empowering Innovation in Robotics Education
