def add_patient_record(patient_record, id, name, diagnoses, doctor):
    with open('patients.txt','a') as patient:
        patient.write(f'{patient_id}|{name}|{diagnoses}|{doctor}\n')

    patient_dict_record = {
        'ID':id,
        'Name': name,
        'Diagnosis':diagnoses,
        'Doctor':doctor
        
    }
    patient_record.append(patient_dict_record)
    print('\nPatient Recorded Successfully!')

def search_patient(patient_record, patient_search):
    for patients in patient_record:
        if not patients['ID']:
            print('That patient is not here!')
            return
        
        
        if patient_search in patients['ID']:
            print(f'{patients['ID']}|{patients['Name']}|{patients['Diagnosis']}|{patients['Doctor']}')
        
       









print('=== Hospital Patient Record System ===',
      '\n\n1. Add Patient Record',
      '\n2. Search Patient by Patient ID',
      '\n3. Exit')
patient_list_record = []
while True:
    choice = input('\nChoice: ')
    if choice == '1':
        patient_id = input('Patient ID: ')
        patient_name = input('Name: ')
        patient_diagnosis = input('Diagnosis: ')
        patient_doctor = input('Doctor: ')
        add_patient_record(patient_list_record, patient_id, patient_name, patient_diagnosis, patient_doctor)
    elif choice == '2':
        search = input('Search Patient By ID: ')
        search_patient(patient_list_record, search)
    elif choice == '3':
        break
    else:
        print('Invalid Choice!')