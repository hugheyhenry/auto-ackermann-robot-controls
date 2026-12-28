import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
import time
import math
import numpy as np

class RobotController(Node):
    def __init__(self):  #This is the constructor for python
        super().__init__('robot_controller')
        self.x = 0.0
        self.y = 0.0
        self.v = 0.0       
        self.w = 0.0
        self.ranges = 0
        self.Right = None
        self.L = 0.26
        self.x0 = None

        self.prevError = None
        self.prevTime = None 

        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_subscription(Odometry, '/odom', self.odomStuff, 10)
        self.create_subscription(LaserScan, '/scan', self.lidarStuff,10)

    def odomStuff(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y
        self.v = msg.twist.twist.linear.x
        self.w = msg.twist.twist.angular.z

        q = msg.pose.pose.orientation
        self.theta = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y**2 + q.z **2))

        if self.x0 == None:
            self.x0 = self.x
        self.control()

    
    def lidarStuff(self, msg):
        return

    def control(self):
        self.goToGoal(4.5, 1)

    def goToGoal(self, x, y):
        dx = x - self.x
        dy = y - self.y
        distance = np.hypot(dx, dy)
        thetaDesired = np.arctan2(dy, dx)

        print(f"X: {self.x:.3f}, "f"Y: {self.y:.3f}, "f"Theta: {np.degrees(self.theta):.2f}")


        error = thetaDesired - self.theta
        error = np.arctan2(np.sin(error), np.cos(error))

        kv = 0.5
        ktheta = 1.0
        msg = Twist()

        if distance > 0.15: 
            v = 0.4
            delta = ktheta * error
            delta = np.clip(delta, -0.45, 0.45)
            msg.linear.x = min(kv * v, 0.7)
            msg.angular.z = (v / self.L) * np.tan(delta)
        
        self.pub.publish(msg)

        
def main():
    rclpy.init()
    robot = RobotController()
    rclpy.spin(robot)

if __name__ == '__main__':
    main()
    
