# auto-ackermann-robot-controls
Hello, this contains all code for my ROSMASTER A1 project. The goal of this project is to practice developing and gain experience with a real time robotic system outside of the classroom / research. This project will include navigation, feedback control, state estimation, and path planning. Software stack includes ROS2, Python, and C++. **GIFS of implemented robot controllers are in /media.**
<img width="767" height="757" alt="image" src="https://github.com/user-attachments/assets/665a1a8d-940b-4b79-8835-5de10e0eeb08" />

# Hardware 
- ROSMASTER A1 Mobile Robot
- Ackermann steering 
- RDK X5 Onboard Computer
- 2D LiDAR
- IMU
- Wheel Encoders
- Aluminum chassis

# Software
- Python
- ROS 2
- NumPy
- Matplotlib
- C++ (planned)

# Project Roadmap

### Phase 1 - Feedback Control and Getting Used to Robot
- [X] ROS 2 hardware communication
- [X] LiDAR and IMU data aquisition
- [X] Velocity and steering comands
- [X] Proportional wall approach controller
- [X] PD wall-following controller
- [X] Odometry position control

### Phase 2 - Modeling and Simulation
- [X] Kinematic model
- [X] Controller Simulation
- [ ] Model Validation
- [ ] System Identification

### Phase 3 - Advanced Control Methods
- [X] Trajectory Planning
- [ ] Pure Pursuit path tracking 
- [ ] Linear Quadratic Regulator (LQR) Control
- [ ] Model Predictive Control (MPC)
- [ ] Controller Analysis and Comparison

### Phase 4 - State Estimation
- [ ] Odometry
- [ ] IMU Integration
- [ ] Kalman Filter
- [ ] Sensor Fusion

## Control Architecture
ROS 2 topics stream sensor measurements that are acted upon by the robot. Velocity commands are given to the robot based on the desired system state, with rear-wheel drive. These include LaserScan LiDAR measurements, Odometry position and velocity feedback, and Twist linear and angular velocity commands.

## Performance Metrics
The controllers will be evaluated through simulation and physical experimentation using these metrics:
- RMSE
- Steady-state Error
- Settling Time
- Max Overshoot
- Computational Cost

## Author

Henry Hughey, 
Georgia Institute of Technology, 
B.S. Mechanical Engineering - Automation and Robotic Systems
