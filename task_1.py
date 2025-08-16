import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        # возрващает список товаров
        return self.__name_items
    
    @property
    def number_items(self):
        # возвращает кол-во товаров в списке
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        # добавляет товар в список
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1
    
    def delete_item_from_check(self, name):
        # удаляет товар из списка
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1
    
    def check_amount(self):
        # считает общую стоимость товаров
        total = []
        for item in self.__name_items:
            if self.__number_items > 10:
                total.append(self.__item_price[item] * 0.9)
            else:
                total.append(self.__item_price[item])
        return sum(total)
    
    def twenty_percent_tax_calculation(self):
        # считает НДС для товаров со ставкой 20%
        twenty_percent_tax = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
        total = []
        for item in twenty_percent_tax:
            if self.__number_items > 10:
                total.append(self.__item_price[item] * 0.9 * 0.2)
            else:
                total.append(self.__item_price[item] * 0.2)
        return sum(total)
    
    def ten_percent_tax_calculation(self):
        # считает НДС для товаров со ставкой 10%
        ten_percent_tax = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
        total = []
        for item in ten_percent_tax:
            if self.__number_items > 10:
                total.append(self.__item_price[item] * 0.9 * 0.1)
            else:
                total.append(self.__item_price[item] * 0.1)
        return sum(total)
    
    def total_tax(self):
        # считает общую сумму НДС для товаров
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    
    @staticmethod
    def get_telephone_number(telephone_number):
        # возвращает номер телефона покупателя
        if type(telephone_number) != int:
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return f'+7{telephone_number}'
    
    @staticmethod
    def get_date_and_time():
        # возвращает дату и время покупки
        date_and_time = []
        now = datetime.datetime.now()
        date = [
            ['часы', lambda x: x.hour], 
            ['минуты', lambda x: x.minute], 
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year]]
        for d in date:
            date_and_time.append(f"{d[0]}: {d[1](now)}")
        return date_and_time
