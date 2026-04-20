
class LocalRecord:
    def __init__(self, pos, max=None, min=None, precision = 0):
        '''instantiates localrecord object'''
        self.pos = (round(pos[0], precision), round(pos[1], precision))
        self.max = max
        self.min = min

    def add_report(self, temp):
        '''updates max annd min when a new report is added'''
        if self.max == None and self.min == None:
            self.max = temp
            self.min = temp
        elif temp > self.max:
            self.max = temp
        elif temp < self.min:
            self.min = temp
        else:
            return

    def __eq__(self, other: 'LocalRecord'):
        '''checks if two localrecord objects positions are equal'''
        return isinstance(other, LocalRecord) and self.pos == other.pos

    def __hash__(self):
        '''hashes based on position'''
        return hash(self.pos)

    def __repr__(self):
        '''string representation of localrecord object'''
        return f"Record(pos={self.pos}, max={self.max}, min={self.min}"

class RecordsMap:

    def __init__(self):
        '''instantiates records map object'''
        self.size = 16
        self.records = [[] for _ in range(self.size)]
        self._len = 0

    def __len__(self):
        '''returns the number of records in the map'''
        return self._len
    
    def add_report(self, pos, temp):
        '''adds a report to the records map'''
        index = self._get_index(pos)
        record_pos = (round(pos[0], 0), round(pos[1], 0))
        for record in self.records[index]:
            if record.pos == record_pos:
                record.add_report(temp)
                return
        new_record = LocalRecord(record_pos)
        new_record.add_report(temp)
        self.records[index].append(new_record)
        self._len += 1
        if self._len / self.size > 0.7:
            self._rehash(self.size * 2)
    
    def __getitem__(self, pos):
        '''returns the record at the given position'''
        index = self._get_index(pos)
        rounded_pos = (round(pos[0], 0), round(pos[1], 0))

        for record in self.records[index]:
            if record.pos == rounded_pos:
                return (record.min, record.max)
        raise KeyError(f"No records for position {rounded_pos}.")
        
    def __contains__(self, pos):
        '''checks if the records map contains a record at the given position'''
        index = self._get_index(pos)
        rounded_pos = (round(pos[0], 0), round(pos[1], 0))

        for record in self.records[index]:
            if record.pos == rounded_pos:
                return True
        return False

    def _rehash(self, m_new): 
        '''rehashes the records map'''
        old_records = self.records
        self.size = m_new
        self.records = [[] for _ in range(self.size)]

        for bucket in old_records:
            for record in bucket:
                self.add_report(record.pos, record.max)
                self.add_report(record.pos, record.min)

    def _get_index(self, pos):
        """find index for hash table"""
        rounded_pos = (round(pos[0], 0), round(pos[1], 0))
        return hash(rounded_pos) % self.size