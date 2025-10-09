# TODO: insert robot code here
import wpilib
import wpilib.drive
import phoenix5


class MyRobot(wpilib.TimedRobot):
    def robotInit(self):
        self.controller = wpilib.XboxController(0)
        self.table = wpilib.SmartDashboard
        self.table.putString("output", "robotInit")
        self.leftDrive1 = phoenix5.WPI_TalonSRX(0)
        self.leftDrive2 = phoenix5.WPI_TalonSRX(1)
        self.rightDrive1 = phoenix5.WPI_TalonSRX(2)
        self.rightDrive2 = phoenix5.WPI_TalonSRX(3)
        self.leftgroup = wpilib.MotorControllerGroup(self.leftDrive1, self.leftDrive2)
        self.rightgroup = wpilib.MotorControllerGroup(
            self.rightDrive1, self.rightDrive2
        )
        self.robotDrive = wpilib.drive.DifferentialDrive(
            self.leftgroup, self.rightgroup
        )
        self.controller = wpilib.XboxController(0)
        self.timer = wpilib.Timer()
        self.rightgroup.setInverted(True)

    def autonomousInit(self):
        self.table.putString("output", "autonomousInit")
        self.timer.restart()

    def autonomousPeriodic(self):
        self.table.putString("output", "autonomousPeriodic")
        if self.timer.get() < 2.0:
            self.robotDrive.arcadeDrive(0.5, 0, squareInputs=False)
        else:
            self.robotDrive.stopMotor()

    def autonomousExit(self):
        self.table.putString("output", "autonomousExit")

    def teleopInit(self):
        self.table.putString("output", "teleopInit")

    def teleopPeriodic(self):
        self.table.putString("output", "teleopPeriodic")
        self.robotDrive.arcadeDrive(
            -self.controller.getLeftY() / 2, -self.controller.getRightX() / 4
        )
        if self.controller.getBButton():
            self.robotDrive.tankDrive(0.5, 0, False)
        if self.controller.getXButton():
            self.robotDrive.tankDrive(0, 0.5, False)

    def teleopExit(self):
        self.table.putString("output", "teleopExit")

    def testInit(self):
        self.table.putString("output", "testInit")

    def testPeriodic(self):
        self.table.putString("output", "testPeriodic")

    def testExit(self):
        self.table.putString("output", "testPeriodic")


if __name__ == "__main__":
    wpilib.run(MyRobot)
