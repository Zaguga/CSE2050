from process import Process

class CircularQueue:
    """A circular queue to allow us to run processes turn-by-turn"""
    
    def __init__(self, processes: list['Process'] = None):
        '''setting up circular queue'''
        if processes:
            self._len = len(processes)
            self._head = processes[0]
            self._d_processes = {}
            for i in range(self._len):
                self._d_processes[processes[i].pid] = processes[i]
                if i == 0 and self._len > 1:#first
                    processes[i].link = processes[i+1]
                    processes[i].prev = processes[-1]
                    self._d_processes[processes[i].pid] = processes[i]
                elif i == self._len-1: #last
                    processes[i].link = processes[0]
                    processes[i].prev = processes[i-1]
                    self._d_processes[processes[i].pid] = processes[i]
                else:#middle
                    processes[i].link = processes[i+1]
                    processes[i].prev = processes[i-1]     
                    self._d_processes[processes[i].pid] = processes[i]
        else:
            self._head = None
            self._len = 0
            self._d_processes = {}

    def __len__(self):
        '''queue length getter'''
        return self._len
    
    def __repr__(self):
        '''queue string representation'''
        repr_string = ''
        repr_string += f'CircularQueue('
        current = self._head
        for i in range(self._len-1):
            repr_string += f'{repr(current)}, '
            current = current.link
        repr_string += f'{repr(current)})'
        return repr_string

    def add_process(self, process: 'Process'):
        '''adding a specific process node to end'''
        if self._head is None:
           self._head = process
           process.link = process
           process.prev = process
           self._d_processes[process.pid] = process
           self._len +=1
        else:
            self._head.prev = process
            process.link = self._head
            current = self._head
            while current.link is not self._head:
                current = current.link
            current.link = process
            process.prev = current
            self._d_processes[process.pid] = process
            self._len += 1

    def remove_process(self, process: 'Process'):
        ''' removing a specific process node in queue'''
        prevprocess: 'Process'
        nextprocess: 'Process'
            
        if self._len == 1:
            current = self._head
            self._head = None
            self._len = 0
            self._d_processes = {}
            return current
        else:
            current = self._head
            if process == self._head:
                prevprocess = current.prev
                prevprocess.link = current.link
                current.prev = prevprocess
                self._head = current.link
                self._len -=1
                self._d_processes.pop(process.pid)
                return current
            else:
                while current is not process:
                    current = current.link
                prevprocess = current.prev
                nextprocess = current.link
                prevprocess.link = nextprocess
                nextprocess.prev = prevprocess
                self._len -=1
                self._d_processes.pop(process.pid)
                return current


    def kill(self, pid):
        '''removing a process by pid'''
        current_process = self._head
        while current_process.pid != pid:
            current_process = current_process.link
        return_process = current_process
        self.remove_process(current_process)
        return return_process


    def run(self, n_cycles):
        """Runs circular queue for n_cycles, giving each process 1 cycle at a time"""
        n_remaining = n_cycles
        return_strings = []   # Using an intermediate list since appending to a string is O(n)

        while n_remaining:
            self._head.cycles -= 1

            if self._head.cycles == 0:
                return_strings.append(f"{self._head.pid} finished after {n_cycles-n_remaining+1} computational cycles.")
                self.remove_process(self._head)

            else:
                self._head = self._head.link
            
            n_remaining -= 1

        return '\n'.join(return_strings)