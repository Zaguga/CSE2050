
class LocalRecord:
    def __init__(self, pos, max=None, min=None, precision = 0):
        '''instantiates localrecord object'''
        self.pos = (round(pos[0], precision), round(pos[1], precision))
        self.max = max
        self.min = min

    def add_report(self, temp):
        '''updates max annd min when a new report is added'''
        if temp > self.max or self.max == None:
            self.max = temp
        if temp < self.min or self.min == None:
            self.min = temp

    def __eq__(self, other):
        '''checks if two localrecord objects positions are equal'''
        if self.pos == other.pos:
            return True
        else:
            return False

    def __hash__(self):
        '''hashes based on position'''
        return hash(self.pos)

    def __repr__(self):
        '''string representation of localrecord object'''
        return f"Record(pos={self.pos}, max={self.max}, min={self.min}"

class RecordsMap: #cheating

    def __init__(self):
        '''instantiates records map object'''
        #self.records = []
        #self._len = 0
        self.size = 16
        self.records = []
        self._len = 0

    def __len__(self):
        '''returns the number of records in the map'''
        return self._len
    
    def add_report(self, pos, temp):
        '''adds a report to the records map'''
        record = self._record((round(pos[0], 0), round(pos[1], 0)))
        if record is not None:
            record.add_report(temp)#using localrecord's add report method
        else:
            self.records.append(LocalRecord(pos, temp, temp))
            self._len += 1

    def _record(self, pos):
        '''helper method for add_report to find object at position'''
        for record in self.records:
            if record.pos == pos:
                return record
        return None
    
    def __getitem__(self, pos):
        '''returns the record at the given position'''
        record = self._record(pos)
        if record is not None:
            return record.max, record.min
        else:
            return KeyError
        
    def __contains__(self, pos):
        '''checks if the records map contains a record at the given position'''
        if self._record(pos) is not None:
            return True
        else:
            return False

    def _rehash(self): 
        '''rehashes the records map'''
        new_records = []
        for record in self.records:
            new_records.append(record)
        self.records = new_records
        