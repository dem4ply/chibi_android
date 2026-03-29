from chibi_command import Command
from chibi_command.wmctrl import Wmctrl
from chibi_hybrid import Chibi_hybrid


class Adb( Command ):
    command = 'adb'

    @Chibi_hybrid
    def shell( cls ):
        return cls( 'shell', )

    @shell.instancemethod
    def shell( self ):
        self.add_args( 'shell' )
        return self

    @Chibi_hybrid
    def screencap( cls ):
        return cls( 'screencap', )

    @screencap.instancemethod
    def screencap( self ):
        self.add_args( 'screencap' )
        return self
