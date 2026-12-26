import PySimpleGUI as sg
import experiment

#NOTE: all commented code was used for debugging while creating the code

def make_win1():    #Main Window

    layout = [[sg.Text('Choose your Operation:')],
              [sg.Button("Add"),sg.Button("Delete")],
              [sg.Button('Exit')]]
    return sg.Window('Tenders Database', layout, finalize=True)

def make_win2():    #Insert Window

    Eheadings,Evalues = experiment.showEmployeeTable() 
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinE = create_table(Eheadings,sorted(Evalues,key = itemgetter(0)),'All Employees')
    
    
    
    Cheadings,Cvalues = experiment.showCustomerTable() 
    #print(Cvalues)
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinC = create_table(Cheadings,sorted(Cvalues,key = itemgetter(0)),'All Customers')
    
    
    
    Iheadings,Ivalues = experiment.showItemsTable() 
    #print(headings,values)
    #sg.Print(experiment.showItemsTable())
    #create_tableWinI = create_table(Iheadings,sorted(Ivalues,key = itemgetter(0)),"All Items")
    
    
    Theadings,Tvalues = experiment.showTenderTable('all') 
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinT = create_table(Theadings,sorted(Tvalues,key = itemgetter(0)),"All Tenders")

        
    INheadings,INvalues = experiment.showInstallationTable() 
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinIN = create_table(INheadings,sorted(INvalues,key = itemgetter(0)),'All Installations')

    employee_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Employee id*'),sg.Input(key='emp_id', enable_events=True)],
              [sg.Text('First Name*'),sg.Input(key='first_name', enable_events=True)],
              [sg.Text('Last Name*'),sg.Input(key='last_name', enable_events=True)],
              [sg.Text('Target'),sg.Input(key='target', enable_events=True)],
              [sg.Button('Add Employee'),sg.Button('Employee Search'),sg.Button('Yearly Performance')],
              [sg.Table(values=Evalues, headings=Eheadings, max_col_width=35,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-E_TABLE-',
                    row_height=25,
                    tooltip='Info')]]

    customer_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Customer id*'),sg.Input(key='customer_id', enable_events=True)],
              [sg.Text('Customer Name*'),sg.Input(key='customer_name', enable_events=True)],
              [sg.Text('Customer Location*'),sg.Input(key='customer_loc', enable_events=True)],
              #[sg.Text('Managing Employee id*'),sg.Input(key='m_emp_id', enable_events=True)],
              [sg.Text('Managing Employee Name*'),sg.OptionMenu(values=experiment.get_namesList(),size=(25,10), default_value='',key='-MEMP_Name-'),sg.Button('Clear Customer Manager Name')],
              [sg.Button('Add Customer'),sg.Button('Add Managing Employee'),sg.Button('Customer Search')],
              [sg.Table(values=Cvalues, headings=Cheadings, max_col_width=35,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-CTABLE-',
                    row_height=25,
                    tooltip='Info')]]

    item_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Item id*'),sg.Input(key='item_id', enable_events=True)],
              [sg.Text('Item Name*'),sg.Input(key='item_name', enable_events=True)],
              [sg.Text('Item Price*'),sg.Input(key='item_price', enable_events=True)],
              [sg.Button('Add Item'),sg.Button('Item Search')],
              [sg.Table(values=Ivalues, headings=Iheadings, max_col_width=35,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-ITABLE-',
                    row_height=25,
                    tooltip='Info')]]

    installation_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Serial Number*'),sg.Input(key='serial_num', enable_events=True),sg.Text('Model*'),sg.Input(key='model', enable_events=True)],
              #[sg.Text('Delivery Date*'),sg.Input(key='delivery_date', enable_events=True)],
              #[sg.Text('Installation Date*'),sg.Input(key='installation_date', enable_events=True)],
              [sg.Text('Delivery Date'),sg.Input(key='delivery_date', size=(20,1),enable_events=True), sg.CalendarButton('Choose Delivery Date', close_when_date_chosen=True,format='%Y-%m-%d'),sg.Button("Clear Delivery Date")],
              [sg.Text('Installation Date'),sg.Input(key='installation_date', size=(20,1)), sg.CalendarButton("Choose Installation Date", close_when_date_chosen=True , format='%Y-%m-%d'),sg.Button("Clear Installation Date")],
              [sg.Text('Installation Location'),sg.Input(key='installation_loc', enable_events=True),
              sg.Text('Warranty Duration'),sg.Input(key='warranty_duration', enable_events=True)],
              #[sg.Text('Customer id*'),sg.Input(key='in_customer_id', enable_events=True)],
              [sg.Text('Customer Name*'),sg.OptionMenu(values=experiment.get_CustomersList(),size=(25,10), default_value='',key='-IN_Cust_Name-'),sg.Button("Clear Customer Name (installation)"),
              sg.Text('Tender Name*'),sg.OptionMenu(values=experiment.get_TendersList(),size=(25,10), default_value='',key='-IN_Tend_Name-'),sg.Button("Clear Tender Name")],
              #[sg.Text('Tender id*'),sg.Input(key='in_tender_id', enable_events=True)],
              [sg.Button('Add Installation'),sg.Button('Installation Search'),sg.Button('Show Installations Report')],
              [sg.Table(values=INvalues, headings=INheadings, max_col_width=35,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-INTABLE-',
                    row_height=25,
                    tooltip='Info')]] 

    tender_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Tender id*'),sg.Input(key='tender_id', enable_events=True),sg.Text('Tender Title*'),sg.Input(key='tender_title', enable_events=True)],
              #[sg.Text('Announced in'),sg.Input(key='announced_in', enable_events=True)],
              #[sg.Text('Submitted in'),sg.Input(key='Submitted_in', enable_events=True)],
              [sg.Text('Announcing Date*'),sg.Input(key='announced_in', size=(20,1),enable_events=True), 
              sg.CalendarButton('Choose Announcing Date', close_when_date_chosen=True,format='%Y-%m-%d'),sg.Button("Clear Announcing Date"),
              sg.Text('Submission Date*'),sg.Input(key='Submitted_in', size=(20,1)), sg.CalendarButton("Choose Submission Date", close_when_date_chosen=True , format='%Y-%m-%d'),sg.Button("Clear Submission Date")],
              #[sg.Text('Submission Date*'),sg.Input(key='Submitted_in', size=(20,1)), sg.CalendarButton("Choose Submission Date", close_when_date_chosen=True , format='%Y-%m-%d'),sg.Button("Clear Submission Date")],
              [sg.Text('Customer Name*'),sg.OptionMenu(values=experiment.get_CustomersList(),size=(25,10), default_value='',key='-Cust_Name-'),sg.Button("Clear Customer Name"),
              sg.Text('Worked by Employee Name*'),sg.OptionMenu(values=experiment.get_namesList(),size=(25,10), default_value='',key='-WEMP_Name-'),sg.Button("Clear Employee Name")],
              #[sg.Text('Customer id*'),sg.Input(key='t_customer_id', enable_events=True)],
              #[sg.Text('Employee id*'),sg.Input(key='t_emp_id', enable_events=True)],
              #[sg.Text('Worked by Employee Name*'),sg.OptionMenu(values=AllEmployeesNames,size=(25,10), default_value='',key='-WEMP_Name-'),sg.Button("Clear Employee Name")],
              #[sg.Text('Offered Item*'),sg.Input(key='OF_item_id', enable_events=True)],
              [sg.Text('Offered Item Name*'),sg.OptionMenu(values=experiment.get_ItemsList(),size=(25,10), default_value='',key='-Oitem_Name-'),sg.Button("Clear Item Name")],
              [sg.Text('Winning Company Name (if lost)'),sg.Input(key='winning_company', enable_events=True)],
              [sg.Button('Add as Won'),sg.Button('Add as Lost'),sg.Button('Tender Search'),sg.Button('Show Won Tenders'),sg.Button('Show Lost Tenders'),sg.Button('Show Tenders Report')],
              [sg.Table(values=Tvalues, headings=Theadings, max_col_width=35,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-T_TABLE-',
                    row_height=25,
                    tooltip='Info')],]

    layout = [[sg.TabGroup([[sg.Tab('Employee', employee_layout, tooltip='tip'), sg.Tab('Customer', customer_layout),sg.Tab('Item', item_layout),
          sg.Tab('Installation', installation_layout),sg.Tab('Tender', tender_layout)]], tooltip='TIP2')],
          [sg.Button('Refresh'),sg.Button('Exit')]]

    


    return sg.Window('Add Window', layout, finalize=True)


def make_win4():    #Delete Window
    
    Eheadings,Evalues = experiment.showEmployeeTable() 
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinE = create_table(Eheadings,sorted(Evalues,key = itemgetter(0)),'All Employees')
    
    
    
    Cheadings,Cvalues = experiment.showCustomerTable() 
    #print(Cvalues)
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinC = create_table(Cheadings,sorted(Cvalues,key = itemgetter(0)),'All Customers')
    
    
    
    Iheadings,Ivalues = experiment.showItemsTable() 
    #print(headings,values)
    #sg.Print(experiment.showItemsTable())
    #create_tableWinI = create_table(Iheadings,sorted(Ivalues,key = itemgetter(0)),"All Items")
    
    
    Theadings,Tvalues = experiment.showTenderTable('all') 
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinT = create_table(Theadings,sorted(Tvalues,key = itemgetter(0)),"All Tenders")

        
    INheadings,INvalues = experiment.showInstallationTable() 
    #print(headings,values)
    #sg.Print(experiment.showEmployeeTable())
    #create_tableWinIN = create_table(INheadings,sorted(INvalues,key = itemgetter(0)),'All Installations')
    
    Eoptions = ['emp_id','first_name', 'last_name', 'target']
    Coptions = ['customer_id','customer_name', 'customer_loc']
    Toptions = ['tender_id','tender_title', 'announced_in', 'submitted_in', 'customer_id','emp_id']
    IToptions = ['item_id','item_name', 'item_price']
    INoptions = ['serial_num','model', 'delivery_date', 'installation_date', 'warranty_duration','installation_loc','customer_id','tender_id']

    employee_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Delete'),sg.OptionMenu(values=Eoptions,size=(4,8), default_value='',key='-E_Att-'),sg.Text('='),
              sg.Input(key='-E_DATA-', enable_events=True),sg.Button('Delete Employee')],
              [sg.Table(values=Evalues, headings=Eheadings, max_col_width=25,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-E_TABLE-',
                    row_height=25,
                    tooltip='Info')]]

    customer_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Delete'),sg.OptionMenu(values=Coptions,size=(4,8), default_value='',key='-C_Att-'),sg.Text('='),
              sg.Input(key='-C_DATA-', enable_events=True),sg.Button('Delete Customer')],
              [sg.Table(values=Cvalues, headings=Cheadings, max_col_width=25,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-CTABLE-',
                    row_height=25,
                    tooltip='Info')]]

    item_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Delete'),sg.OptionMenu(values=IToptions,size=(4,8), default_value='',key='-IT_Att-'),sg.Text('='),
              sg.Input(key='-IT_DATA-', enable_events=True),sg.Button('Delete Item')],
              [sg.Table(values=Ivalues, headings=Iheadings, max_col_width=25,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-ITABLE-',
                    row_height=25,
                    tooltip='Info')]]

    installation_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Delete'),sg.OptionMenu(values=INoptions,size=(4,8), default_value='',key='-IN_Att-'),sg.Text('='),
              sg.Input(key='-IN_DATA-', enable_events=True),sg.Button('Delete Installation')],
              [sg.Table(values=INvalues, headings=INheadings, max_col_width=25,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-INTABLE-',
                    row_height=25,
                    tooltip='Info')]] 

    tender_layout = [[sg.Text('Fill the fields below')],
              [sg.Text('Delete'),sg.OptionMenu(values=Toptions,size=(4,8), default_value='',key='-T_Att-'),sg.Text('='),
              sg.Input(key='-T_DATA-', enable_events=True),sg.Button('Delete Tender')],
              [sg.Table(values=Tvalues, headings=Theadings, max_col_width=25,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-T_TABLE-',
                    row_height=25,
                    tooltip='Info')],]

    layout = [[sg.TabGroup([[sg.Tab('Employee', employee_layout, tooltip='tip'), sg.Tab('Customer', customer_layout),sg.Tab('Item', item_layout),
          sg.Tab('Installation', installation_layout),sg.Tab('Tender', tender_layout)]], tooltip='TIP2')],
          [sg.Button('Refresh'),sg.Button('Exit')]]

   

    return sg.Window('Delete Window', layout, finalize=True)    

def create_table(headings,values,selected_table):
    table_layout = [
    [sg.Table(values=values, headings=headings, max_col_width=25,
                    auto_size_columns=True,
                    display_row_numbers=True,
                    justification='left',
                    num_rows=10,
                    key='-TABLE-',
                    row_height=25,
                    tooltip='Info')]]
    return sg.Window("{} Information".format(selected_table),table_layout, finalize=True)


def matching_rows(rows, searches):
    """Rows whose columns equal the filled-in fields. searches = [(column number, text), ...]"""
    wanted = [(column, str(text).strip().casefold()) for column, text in searches if text and str(text).strip()]
    return [row for row in rows
            if all(row[column] is not None and str(row[column]).strip().casefold() == text for column, text in wanted)]


def refresh(window):
    """Reload every table, and the drop-down lists if the window has them."""
    window['-E_TABLE-'].update(values=experiment.showEmployeeTable()[1])
    window['-CTABLE-'].update(values=experiment.showCustomerTable()[1])
    window['-ITABLE-'].update(values=experiment.showItemsTable()[1])
    window['-T_TABLE-'].update(values=experiment.showTenderTable('all')[1])
    window['-INTABLE-'].update(values=experiment.showInstallationTable()[1])
    lists = {'-MEMP_Name-': experiment.get_namesList, '-WEMP_Name-': experiment.get_namesList,
             '-Cust_Name-': experiment.get_CustomersList, '-IN_Cust_Name-': experiment.get_CustomersList,
             '-Oitem_Name-': experiment.get_ItemsList, '-IN_Tend_Name-': experiment.get_TendersList}
    for key, get_values in lists.items():
        if key in window.AllKeysDict:
            window[key].update(values=get_values())


def report(window, error, message):
    """Show the error, or the success message with fresh tables."""
    if error is None:
        refresh(window)
        sg.popup(message)
    else:
        sg.popup_error(error)


def check_dates(first, second):
    # Dates are YYYY-MM-DD text, so comparing the text compares the dates
    if not first or not second:
        raise ValueError('Please choose both dates.')
    if first > second:
        raise ValueError('Invalid dates: the first date is after the second.')


# Buttons that open a table window: title and the function that loads it
TABLES = {
    'Yearly Performance': ('Employees Yearly Report', experiment.get_EmployeesYearlyPerformance),
    'Show Tenders Report': ('Tenders Yearly Report', experiment.get_TendersYearlyReport),
    'Show Installations Report': ('Installations Yearly Report', experiment.get_InstallationsYearlyReport),
    'Show Won Tenders': ('Won Tenders', lambda: experiment.showTenderTable('won')),
    'Show Lost Tenders': ('Lost Tenders', lambda: experiment.showTenderTable('lost')),
}

# Search buttons: table to fill, loader, and the input key for each column number
SEARCHES = {
    'Employee Search': ('-E_TABLE-', experiment.showEmployeeTable,
                        {0: 'emp_id', 1: 'first_name', 2: 'last_name', 3: 'target'}),
    'Customer Search': ('-CTABLE-', experiment.showCustomerTable,
                        {0: 'customer_id', 1: 'customer_name', 2: 'customer_loc', 3: '-MEMP_Name-'}),
    'Item Search': ('-ITABLE-', experiment.showItemsTable, {0: 'item_id', 1: 'item_name', 2: 'item_price'}),
    'Installation Search': ('-INTABLE-', experiment.showInstallationTable,
                            {0: 'serial_num', 1: 'model', 2: 'delivery_date', 3: 'installation_date',
                             4: 'warranty_duration', 5: 'installation_loc', 6: '-IN_Cust_Name-'}),
    'Tender Search': ('-T_TABLE-', lambda: experiment.showTenderTable('all'),
                      {0: 'tender_id', 1: 'tender_title', 2: '-Oitem_Name-', 3: 'announced_in',
                       4: 'Submitted_in', 5: '-Cust_Name-', 6: '-WEMP_Name-'}),
}

# Delete buttons: database table, attribute key, value key
DELETES = {
    'Delete Employee': ('employees', '-E_Att-', '-E_DATA-'),
    'Delete Customer': ('customers', '-C_Att-', '-C_DATA-'),
    'Delete Installation': ('installations', '-IN_Att-', '-IN_DATA-'),
    'Delete Item': ('items', '-IT_Att-', '-IT_DATA-'),
    'Delete Tender': ('tenders', '-T_Att-', '-T_DATA-'),
}

# Clear buttons and the field each one empties
CLEARS = {
    'Clear Customer Manager Name': '-MEMP_Name-', 'Clear Customer Name (installation)': '-IN_Cust_Name-',
    'Clear Customer Name': '-Cust_Name-', 'Clear Tender Name': '-IN_Tend_Name-',
    'Clear Employee Name': '-WEMP_Name-', 'Clear Item Name': '-Oitem_Name-',
    'Clear Delivery Date': 'delivery_date', 'Clear Installation Date': 'installation_date',
    'Clear Announcing Date': 'announced_in', 'Clear Submission Date': 'Submitted_in',
}


def handle(window, event, values):
    """Do what a button asks. Errors are shown by the event loop."""
    if event == 'Add':
        make_win2()
    elif event == 'Delete':
        make_win4()
    elif event == 'Refresh':
        refresh(window)
    elif event in TABLES:
        title, load = TABLES[event]
        headings, rows = load()
        create_table(headings, rows, title)
    elif event in SEARCHES:
        key, load, fields = SEARCHES[event]
        searches = [(column, values[field]) for column, field in fields.items()]
        if event == 'Installation Search' and values['-IN_Tend_Name-']:
            searches.append((7, experiment.tender_id(values['-IN_Tend_Name-'])))
        window[key].update(values=matching_rows(load()[1], searches))
    elif event in CLEARS:
        window[CLEARS[event]].update("")

    elif event == 'Add Employee':
        report(window, experiment.Employee(values['emp_id'], values['first_name'].strip(),
                                           values['last_name'].strip(), values['target']), 'Employee added')
    elif event == 'Add Customer':
        report(window, experiment.customer(values['customer_id'], values['customer_name'].strip(),
                                           values['customer_loc'].strip()), 'Customer added')
    elif event == 'Add Managing Employee':
        report(window, experiment.managed_by(values['customer_id'],
                                             experiment.employee_id(values['-MEMP_Name-'])), 'Added')
    elif event == 'Add Item':
        report(window, experiment.item(values['item_id'], values['item_name'].strip(),
                                       values['item_price']), 'Item added')
    elif event in ('Add as Won', 'Add as Lost'):
        check_dates(values['announced_in'], values['Submitted_in'])
        lost = event == 'Add as Lost'
        if lost and not values['winning_company'].strip():
            raise ValueError('Please enter the winning company.')
        error = experiment.add_tender(values['tender_id'], values['tender_title'].strip(),
                                      values['announced_in'], values['Submitted_in'],
                                      experiment.customer_id(values['-Cust_Name-']),
                                      experiment.employee_id(values['-WEMP_Name-']),
                                      experiment.item_id(values['-Oitem_Name-']),
                                      values['winning_company'].strip() if lost else None)
        report(window, error, 'Lost tender added' if lost else 'Won tender added')
    elif event == 'Add Installation':
        check_dates(values['delivery_date'], values['installation_date'])
        error = experiment.Installation(values['serial_num'].strip(), values['model'].strip(),
                                        values['delivery_date'], values['installation_date'],
                                        values['warranty_duration'], values['installation_loc'].strip(),
                                        experiment.customer_id(values['-IN_Cust_Name-']),
                                        experiment.tender_id(values['-IN_Tend_Name-']))
        report(window, error, 'New installation added')

    elif event in DELETES:
        table, attribute_key, value_key = DELETES[event]
        attribute, value = values[attribute_key], values[value_key]
        if not attribute or not value.strip():
            raise ValueError('Please choose a field and enter a value.')
        if sg.popup_yes_no(f'Delete every row in {table} where {attribute} = {value}?\n'
                           'Records that depend on them are deleted too.') != 'Yes':
            return
        deleted = experiment.deleteQuery(table, attribute, value)
        if isinstance(deleted, Exception):
            raise deleted
        refresh(window)
        sg.popup(f'{deleted} row(s) deleted')


def run():
    mainWindow = make_win1()
    while True:             # Event Loop
        window, event, values = sg.read_all_windows()
        if event == sg.WIN_CLOSED or event == 'Exit':
            window.close()
            if window == mainWindow:     # closing the main window exits the program
                break
            continue
        try:
            handle(window, event, values)
        except Exception as error:
            sg.popup_error(error)


if __name__ == '__main__':
    run()
