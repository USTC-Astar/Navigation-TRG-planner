#!/usr/bin/env python3

"""连接 RViz 交互工具与 TRG-Planner，并可自动发送一组演示起终点。"""

import rospy
from geometry_msgs.msg import PoseStamped, PoseWithCovarianceStamped
from nav_msgs.msg import Odometry
from visualization_msgs.msg import MarkerArray
from rospy.exceptions import ROSException


class RvizDemoBridge:
    def __init__(self):
        self.frame_id = rospy.get_param("~frame_id", "map")
        self.auto_demo = rospy.get_param("~auto_demo", True)
        self.start = [
            rospy.get_param("~start_x", 0.0),
            rospy.get_param("~start_y", 0.0),
            rospy.get_param("~start_z", 0.85),
        ]
        self.goal = [
            rospy.get_param("~goal_x", 20.0),
            rospy.get_param("~goal_y", 20.0),
            rospy.get_param("~goal_z", 0.25),
        ]
        self.graph_ready = False
        self.auto_goal_sent = False

        # 使用 latch 保留最近状态，避免规划器稍晚订阅时丢失初始化消息。
        self.odom_pub = rospy.Publisher(
            "/fake_robot_pose", Odometry, queue_size=2, latch=True
        )
        self.goal_pub = rospy.Publisher(
            "/fake_goal", PoseStamped, queue_size=2, latch=True
        )

        rospy.Subscriber(
            "/initialpose", PoseWithCovarianceStamped, self.initial_pose_callback
        )
        rospy.Subscriber(
            "/move_base_simple/goal", PoseStamped, self.goal_callback
        )
        rospy.Subscriber(
            "/trg/debug/default_globalTRG", MarkerArray, self.graph_callback
        )

        # 周期发布里程计，让 RViz 和规划器始终拥有一致的当前机器人位置。
        self.pose_timer = rospy.Timer(rospy.Duration(0.5), self.publish_current_pose)

    def make_odom(self):
        msg = Odometry()
        msg.header.stamp = rospy.Time.now()
        msg.header.frame_id = self.frame_id
        msg.child_frame_id = "base_link"
        msg.pose.pose.position.x = self.start[0]
        msg.pose.pose.position.y = self.start[1]
        msg.pose.pose.position.z = self.start[2]
        msg.pose.pose.orientation.w = 1.0
        return msg

    def publish_current_pose(self, _event=None):
        # roslaunch 关闭节点时 Timer 线程可能比 publisher 先退出，避免产生误导性的
        # "publish() to a closed topic" 回溯。
        if rospy.is_shutdown():
            return
        try:
            self.odom_pub.publish(self.make_odom())
        except ROSException:
            if not rospy.is_shutdown():
                raise

    def initial_pose_callback(self, msg):
        pose = msg.pose.pose
        self.start = [pose.position.x, pose.position.y, pose.position.z]
        self.odom_pub.publish(self.make_odom())
        rospy.loginfo(
            "更新 TRG 起点: x=%.2f, y=%.2f, z=%.2f", *self.start
        )

    def goal_callback(self, msg):
        # RViz 的 2D Nav Goal 直接转发给论文代码的目标话题。
        msg.header.stamp = rospy.Time.now()
        msg.header.frame_id = self.frame_id
        self.goal_pub.publish(msg)
        rospy.loginfo(
            "发送 TRG 目标: x=%.2f, y=%.2f",
            msg.pose.position.x,
            msg.pose.position.y,
        )

    def graph_callback(self, msg):
        if self.graph_ready:
            return

        # MarkerArray 首项通常是 DELETEALL；只有出现带点的 Marker 才说明图已完成。
        self.graph_ready = any(marker.points for marker in msg.markers)
        if self.graph_ready:
            rospy.loginfo("TRG 图已就绪，可在 RViz 中交互规划")
            if self.auto_demo and not self.auto_goal_sent:
                rospy.Timer(rospy.Duration(0.5), self.publish_auto_goal, oneshot=True)

    def publish_auto_goal(self, _event):
        if self.auto_goal_sent:
            return
        msg = PoseStamped()
        msg.header.stamp = rospy.Time.now()
        msg.header.frame_id = self.frame_id
        msg.pose.position.x = self.goal[0]
        msg.pose.position.y = self.goal[1]
        msg.pose.position.z = self.goal[2]
        msg.pose.orientation.w = 1.0
        self.goal_pub.publish(msg)
        self.auto_goal_sent = True
        rospy.loginfo(
            "自动演示目标已发送: x=%.2f, y=%.2f, z=%.2f", *self.goal
        )


if __name__ == "__main__":
    rospy.init_node("trg_rviz_demo_bridge")
    RvizDemoBridge()
    rospy.spin()
