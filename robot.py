# TODO: insert robot code here
import wpilib

from commands2 import CommandScheduler, Command

from robotcontainer import RobotContainer


class MyRobot(wpilib.TimedRobot):
    autonomous_command: Command

    def robotInit(self):
        self.robot_container = RobotContainer()

    def robotPeriodic(self) -> None:
        CommandScheduler.getInstance().run()

    def autonomousInit(self):
        self.autonomous_command = self.robot_container.get_autonomous_command()
        self.autonomous_command.schedule()

    def autonomousPeriodic(self): ...

    def autonomousExit(self):
        self.autonomous_command.cancel()

    def teleopInit(self):
        self.robot_container.set_teleop_bindings()

    def teleopPeriodic(self): ...

    def teleopExit(self): ...

    def testInit(self): ...

    def testPeriodic(self): ...

    def testExit(self): ...


if __name__ == "__main__":
    wpilib.run(MyRobot)
