# coding: cp1251
import telebot

bot = telebot.TeleBot("<your-token>")
users = {}

@bot.message_handler(regexp="(\s+|^)[пПnрРp]?[3ЗзВBвПnпрРpPАaAаОoO0о]?[сСcCиИuUОoO0оАaAаыЫуУyтТT]?[Ппn][иИuUeEеЕ][зЗ3][ДдDd]\w*[\?\,\.\;\-]*|(\s+|^)[рРpPпПn]?[рРpPоОoO0аАaAзЗ3]?[оОoO0иИuUаАaAcCсСзЗ3тТTуУy]?[XxХх][уУy][йЙеЕeEeяЯ9юЮ]\w*[\?\,\.\;\-]*|(\s+|^)[зЗ3][аАaA][лЛ][уУy][ппПn]\w*[\?\,\.\;\-]*|(\s+|^)[бпПnБ6][лЛ][яЯ9]([дтДТDT]\w*)?[\?\,\.\;\-]*|(\s+|^)(([зЗоОoO03]?[аАaAтТT]?[ъЪ]?)|(\w+[оОOo0еЕeE]))?[еЕeEиИuUёЁ][бБ6пП]([аАaAиИuUуУy]\w*)?[\?\,\.\;\-]*")
def handle_message(message):
    if message.from_user.id in users:
        users[message.from_user.id] = int(users[message.from_user.id]) + 1
        if users[message.from_user.id] > 3:
            try:
                bot.kick_chat_member(message.chat.id, message.from_user.id)
                bot.send_message(message.chat.id, "Пользователь с именем " + str(message.from_user.first_name) + " удалён за несоблюдение правил беседы")
                users[message.from_user.id] = 0
            except Exception as ex:
                bot.send_message(message.chat.id, str(ex))
        elif users[message.from_user.id] == 3:
            bot.send_message(message.chat.id, str(message.from_user.first_name) + ", у вас последнее предупреждение. Настоятельно советую вам подбирать слова иначе я буду вынужден вас удалить из этой беседы!")
        else:
            bot.send_message(message.chat.id, str(message.from_user.first_name) + ", у вас уже " + str(users[message.from_user.id])
                         + " предупреждения!") 
    else:
        users[message.from_user.id] = 1
        bot.send_message(message.chat.id, str(message.from_user.first_name) + ", у вас первое предупреждение за использование мата в сообщениях данной беседы")

bot.polling(none_stop=True)