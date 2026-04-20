class Process:
    def __init__(self, pid, cycles=100):
        '''sets up process nodes'''
        self.pid = pid
        self.cycles = cycles
        self.link = None
        self.prev = None

    def __eq__(self, other: 'Process'):
        '''comparing pids'''
        if other is not None:
            if self.pid == other.pid:
                return True
            else:
                return False
        else:
            return False
        
    def __repr__(self):
        '''to string for process nodes'''
        return f'Process({self.pid}, {self.cycles})'
    
        