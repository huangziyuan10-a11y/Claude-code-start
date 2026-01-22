#!/usr/bin/env python3
"""
Universal Robot Blade Coating Script for SAMs on ITO
Requires: pip install ur-rtde
"""

import rtde_control
import rtde_receive
import time

class URBladeCoater:
    def __init__(self, robot_ip="192.168.1.100"):
        """
        Initialize connection to Universal Robot

        Args:
            robot_ip: IP address of your UR robot (check on teach pendant)
        """
        print(f"Connecting to UR robot at {robot_ip}...")
        self.rtde_c = rtde_control.RTDEControlInterface(robot_ip)
        self.rtde_r = rtde_receive.RTDEReceiveInterface(robot_ip)
        print("Connected successfully!")

        # Coating parameters (adjust these for your application)
        self.coating_speed = 0.05  # m/s (50 mm/s)
        self.coating_acceleration = 0.1  # m/s²
        self.blade_height = 0.001  # 1mm above substrate

    def move_to_position(self, x, y, z, speed=0.1, acceleration=0.3):
        """
        Move robot to specified position (in meters)

        Args:
            x, y, z: Position in meters relative to robot base
            speed: Movement speed (m/s)
            acceleration: Movement acceleration (m/s²)
        """
        # Get current pose
        current_pose = self.rtde_r.getActualTCPPose()

        # Create new pose with updated position
        target_pose = [x, y, z, current_pose[3], current_pose[4], current_pose[5]]

        # Move to target
        self.rtde_c.moveL(target_pose, speed, acceleration)
        print(f"Moved to position: X={x*1000:.1f}mm, Y={y*1000:.1f}mm, Z={z*1000:.1f}mm")

    def blade_coat_line(self, start_x, start_y, end_x, end_y, z_height):
        """
        Perform a single blade coating stroke

        Args:
            start_x, start_y: Starting position (meters)
            end_x, end_y: Ending position (meters)
            z_height: Height of blade above substrate (meters)
        """
        print("\n=== Starting Blade Coating ===")

        # Move to starting position (lift up first for safety)
        print("Moving to start position...")
        self.move_to_position(start_x, start_y, z_height + 0.05)  # 50mm above

        # Lower to coating height
        print("Lowering to coating height...")
        self.move_to_position(start_x, start_y, z_height)

        # Perform coating stroke at controlled speed
        print(f"Coating at {self.coating_speed*1000:.1f} mm/s...")
        current_pose = self.rtde_r.getActualTCPPose()
        target_pose = [end_x, end_y, z_height, current_pose[3], current_pose[4], current_pose[5]]
        self.rtde_c.moveL(target_pose, self.coating_speed, self.coating_acceleration)

        # Lift blade after coating
        print("Lifting blade...")
        self.move_to_position(end_x, end_y, z_height + 0.05)

        print("=== Coating Complete ===\n")

    def coat_grid_pattern(self, rows=3, cols=3, spacing=0.02):
        """
        Coat multiple samples in a grid pattern

        Args:
            rows: Number of rows
            cols: Number of columns
            spacing: Distance between samples (meters)
        """
        # Define coating area relative to robot base (ADJUST THESE!)
        base_x = 0.3  # 300mm from robot base
        base_y = 0.2  # 200mm from robot base
        base_z = 0.1  # 100mm height
        coating_length = 0.05  # 50mm coating stroke

        print(f"Starting grid coating: {rows}x{cols} samples")

        for row in range(rows):
            for col in range(cols):
                print(f"\nCoating sample [{row+1}, {col+1}]")

                # Calculate position for this sample
                start_x = base_x + (col * spacing)
                start_y = base_y + (row * spacing)
                end_x = start_x + coating_length
                end_y = start_y

                # Perform coating
                self.blade_coat_line(start_x, start_y, end_x, end_y, base_z)

                # Wait between samples (for solution to settle, etc.)
                time.sleep(2)

        print("\n=== All samples coated! ===")

    def go_home(self):
        """Move robot to home position"""
        print("Moving to home position...")
        self.rtde_c.moveJ([0, -1.57, -1.57, -1.57, 1.57, 0], 0.5, 0.3)

    def stop(self):
        """Emergency stop"""
        self.rtde_c.stopScript()
        print("STOPPED!")

    def disconnect(self):
        """Disconnect from robot"""
        self.rtde_c.disconnect()
        print("Disconnected from robot")


def main():
    """
    Main execution function
    """
    # IMPORTANT: Replace with your robot's IP address
    # You can find this on the UR teach pendant under Settings > System > Network
    ROBOT_IP = "192.168.1.100"  # CHANGE THIS!

    try:
        # Initialize robot
        coater = URBladeCoater(ROBOT_IP)

        # Example 1: Single coating stroke
        print("\n--- Example 1: Single Coating ---")
        # Coordinates in meters (adjust for your setup!)
        # coater.blade_coat_line(
        #     start_x=0.3, start_y=0.2,  # Start position
        #     end_x=0.35, end_y=0.2,      # End position (50mm stroke)
        #     z_height=0.1                 # Height above table
        # )

        # Example 2: Grid of samples (UNCOMMENT TO USE)
        # print("\n--- Example 2: Grid Coating ---")
        # coater.coat_grid_pattern(rows=3, cols=3, spacing=0.03)

        # Return to home position
        # coater.go_home()

        print("\n*** SCRIPT COMPLETE ***")
        print("NOTE: Commented out movements for safety.")
        print("Uncomment the examples above after verifying positions!")

    except KeyboardInterrupt:
        print("\nInterrupted by user")
        coater.stop()
    except Exception as e:
        print(f"\nError: {e}")
    finally:
        # Always disconnect
        coater.disconnect()


if __name__ == "__main__":
    main()
