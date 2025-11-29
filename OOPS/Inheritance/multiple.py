class Hospital:
    def __init__(self,hos_name,add):
        self.hos_name=hos_name
        self.add=add

class Doctor:
    def __init__(self,doc_name,spec):
        self.doc_name=doc_name
        self.spec=spec

class Patient(Hospital,Doctor):
    def __init__(self, hos_name, add,doc_name,spec,pat_name,disease,bill):
        Hospital.__init__(self,hos_name, add)
        Doctor.__init__(self,doc_name,spec)
        self.pat_name=pat_name
        self.disease=disease
        self.bill=bill

    def show(self):
        print(f""" Hosp name:{self.hos_name} address:{self.add} 
              Doctor name:{self.doc_name} spec:{self.spec} 
         patient name:{self.pat_name} disease :{self.disease} bill :{self.bill}""")


p=Patient("KM","Deccan","Blake","Heart spec","Anuj","heart attack",6700000)
p.show()