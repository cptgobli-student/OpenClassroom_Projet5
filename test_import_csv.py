from datetime import datetime
import unittest
import sys
import os
import io
import csv
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))
import  import_csv 
class TestImportCSV(unittest.TestCase):
    def test_parse_date_valid(self):
        result = import_csv.parse_date(" 2023-05-12 ")
        assert result == datetime(2023, 5, 12)

    def test_read_csv_mockdata(self):
        csv_content = (
            "Name;Age;Gender;Blood Type;Medical Condition;Medication;Test Results;"
            "Date of Admission;Doctor;Hospital;Insurance Provider;Billing Amount;"
            "Room Number;Admission Type;Discharge Date\n"
            "John Doe;30;Male;O+;Diabetes;Insulin;Normal;"
            "2023-01-01;Dr Smith;City Hospital;Aetna;1500.50;101;Emergency;2023-01-05"
        )
    
        file = io.StringIO(csv_content)
        reader = csv.DictReader(file, delimiter=";")
        rows = list(reader)
    
        assert len(rows) == 1
        assert rows[0]["Name"] == "John Doe"
        assert int(rows[0]["Age"]) == 30
if __name__=="__main__":
    unittest.main()
