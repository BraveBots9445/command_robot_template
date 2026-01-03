from commands2 import Command, CommandScheduler
from ntcore import NetworkTableInstance
from wpilib import (
    DriverStation,
    RobotBase,
    SmartDashboard,
    TimedRobot,
    run,
    DataLogManager,
)
import wpilib

from wpimath.geometry import Pose3d, Translation3d, Rotation3d, Rotation2d
from wpimath.units import inchesToMeters


from robotcontainer import RobotContainer


class Robot(TimedRobot):
    m_autonomousCommand: Command
    m_robotContainer: RobotContainer
    curr_auto: str = ""
    prev_auto: str = ""

    # Initialize Robot
    def robotInit(self):
        self.m_robotContainer = RobotContainer()
        DataLogManager.start()
        DriverStation.startDataLog(DataLogManager.getLog())

    def robotPeriodic(self) -> None:
        try:
            CommandScheduler.getInstance().run()
        except Exception as e:
            wpilib.reportError(f"Got Error from Command Scheduler: {e}", True)
        # if self.m_robotContainer:
        #     self.m_robotContainer.periodic()

    def autonomousInit(self):
        self.m_autonomousCommand = self.m_robotContainer.get_auto_command()
        CommandScheduler.getInstance().schedule(self.m_autonomousCommand)

    def autonomousPeriodic(self):
        pass

    def autonomousExit(self):
        if self.m_autonomousCommand:
            self.m_autonomousCommand.cancel()

    # Teleop Robot Functions
    def teleopInit(self):
        self.m_robotContainer.set_teleop_bindings()

    def teleopPeriodic(self):
        pass

    def teleopExit(self):
        pass

    # Test Robot Functions
    def testInit(self) -> None:
        pass

    def testPeriodic(self):
        pass

    def testExit(self):
        pass

    # Disabled Robot Functions
    def disabledInit(self):
        pass

    def disabledPeriodic(self) -> None:
        pass

    def disabledExit(self):
        pass

    def _simulationInit(self) -> None:
        self.nettable = NetworkTableInstance.getDefault().getTable("Mechanism3dPoses")
        self.zero_posepub = self.nettable.getStructArrayTopic(
            "ZeroPoses", Pose3d
        ).publish()
        self.final_posepub = self.nettable.getStructArrayTopic(
            "FinalPoses", Pose3d
        ).publish()
        return super()._simulationInit()

    def _simulationPeriodic(self) -> None:
        pass