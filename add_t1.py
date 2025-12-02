types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}


def delete_duplicates(tickets_dict):
    for index, tasks_list in tickets_dict.items():
        if index == len(tickets_dict):
            break
        for task in tasks_list:
            for el in range(index + 1, len(tickets_dict) + 1):
                if task in tickets_dict[el]:
                    tickets_dict[el].remove(task)
    return tickets_dict


def bind_severity_with_tickets(types_dict, tickets_dict):
    # delete_duplicates(tickets_dict)
    tickets_by_type = {}
    for index, type in types_dict.items():
        tickets_by_type[type] = tickets_dict[index]
    return tickets_by_type
