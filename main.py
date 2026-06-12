import telebot
import logging
from config import *
from telebot.types import ReplyKeyboardMarkup,ReplyKeyboardRemove,InlineKeyboardMarkup,InlineKeyboardButton
from texts import texts
from DML import insert_client_data,insert_lawer_data,insert_appoinment_table
from DQL import get_table_client,get_table_lawer,get_cid_client,get_cid_lawer,get_parvande_lawer,get_name_lawer,get_table_appoinment,get_cid_client_appoinment,get_id_number_lawer,get_id_day_hour_appo,get_lawer_id_appoinment
from DELETE_FORMAT import delete_client_data,delete_lawer_data,delete_appoinment_data
telebot.apihelper.API_URL='https://tapi.bale.ai/bot{0}/{1}'
API_TOKEN='1988164064:Gq2smZXPVHZrzc8O5AtZg2o0FJmKQJ1Yvjs'
bot = telebot.TeleBot(API_TOKEN)
logging.basicConfig(level=logging.DEBUG,filename='projject.log',format=f'%(asctime)s-%(levelname)s-%(message)s')
user_steps=dict()
logging.debug('dictionary user_steps created')
user_client=dict()
logging.debug('dictionary user_client created')
user_lawer=dict()
logging.debug('dictionary user_lawer created')
user_appo=dict()
logging.debug('dictionary user_appo created')
time=15
hideboard=ReplyKeyboardRemove()
message_id={
    'start'     : 5885,
}
commands={
    'start'   :  texts['say welcome to user'],  
    'help'      :  texts['help the user'],
}
def listener(messages):
    for m in messages:
        if m.content_type == 'text':
            print(str(m.chat.first_name) + " [" + str(m.chat.id) + "]: " + m.text)
def gen_time(time):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('➖', callback_data=f'change_{int(time)-5}'), 
    InlineKeyboardButton(f'{time}', callback_data='change_15'),
    InlineKeyboardButton('➕', callback_data=f'change_{int(time)+5}'))
    markup.add(InlineKeyboardButton(texts['add_time'], callback_data='add_t'))
    return markup
    logging.debug('the table time created')
def gen_text(time):
    price=time/5*40
    text=f'شما میتوانید زمان مشاوره خود را انتخاب کنید🕐\n حداقل زمان پیشنهادی :15 دقیقه🕐\n حداکثر زمان پیشنهادی: 60 دقیقه🕐 \n هزینه مشاوره به ازای 15 دقیقه:120.0 هزار تومان\n هزینه به ازای هر پنج دقیقه:40.0 هزار تومان\n هزینه مشاوره شما:{price}هزار تومان'
    return text
    logging.debug('the price calculated')
bot.set_update_listener(listener)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    cid=message.chat.id
    bot.copy_message(cid,chanel,message_id['start'])
    logging.info('the welcome message sent to user')
    keyboard=ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(texts['account👤'])
    keyboard.add(texts['appoinment⚖️'])
    keyboard.add(texts['guide🔎'])
    bot.send_message(cid,texts['please_check_the_info'],reply_markup=keyboard)
    logging.info('user can choose account,guide and appoinment')
@bot.message_handler(func=lambda message:message.text==texts['account👤'])
def create_account_handler(message):
    cid=message.chat.id
    logging.info('user chose account')
    markup=InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(texts['create_account👤'],callback_data='create'))
    markup.add(InlineKeyboardButton(texts['delete_account👤'],callback_data='delete'))
    markup.add(InlineKeyboardButton(texts['show_account👤'],callback_data='show'))
    markup.add(InlineKeyboardButton(texts['show client appoinment for lawer👤'],callback_data='appo_lawer_show'))
    bot.send_message(cid,texts['choose'],reply_markup=markup)
    logging.info('user can choose create,deleteand show account and show client appoinment for lawer')
@bot.message_handler(func=lambda message:message.text==texts['appoinment⚖️'])
def appoinment_handler(message):
    cid=message.chat.id
    logging.info('user chose appoinment')
    markup=InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(texts['make_appoinment⚖️'],callback_data='make_appo'))
    markup.add(InlineKeyboardButton(texts['show_appoinment⚖️'],callback_data='show_appo'))
    markup.add(InlineKeyboardButton(texts['delete_appoinment⚖️'],callback_data='delete_appo'))
    bot.send_message(cid,texts['choose'],reply_markup=markup)
    logging.info('user can choose make,show and delete appoinment')
@bot.message_handler(func=lambda message:message.text==texts['guide🔎'])
def guide_handler(message):
    cid=message.chat.id
    logging.info('user chose guide')
    markup=InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(texts['using guide🔎'],callback_data='use_guide'))
    markup.add(InlineKeyboardButton(texts['information about cases🔎'],callback_data='info_case'))
    bot.send_message(cid,texts['choose'],reply_markup=markup)   
    logging.info('user can chose using guide and information about cases')
@bot.callback_query_handler(func=lambda call:True)    
def callback_handler(call):
    global time
    call_id=call.id
    cid=call.message.chat.id 
    mid=call.message.id
    data=call.data
    user_client.setdefault(cid, dict())
    logging.info('cid user added to user_client')
    user_lawer.setdefault(cid,dict()) 
    logging.info('cid added user to user_lawer')
    user_appo.setdefault(cid,dict())
    logging.info('cid added user to user_appo')
    if data=='create':
        logging.info('user chose create account')
        bot.answer_callback_query(call_id,texts['create account choosen'])   
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:
            bot.send_message(cid,texts['you have an account'])
            logging.warning('user had an account')
        elif cid_lawer:
            bot.send_message(cid,texts['you have an account'])
            logging.warning('user had an account')
        else:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(texts['create lawer account👤'],callback_data='create_lawer'))
            markup.add(InlineKeyboardButton(texts['create client account👤'],callback_data='create_client'))
            bot.send_message(cid,texts['choose'],reply_markup=markup)
            logging.info('user can choose create client account and create lawer account')
    elif data=='create_client':
        logging.info('user chose create client account')
        bot.answer_callback_query(call_id,texts['client choosen']) 
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:
            bot.send_message(cid,texts['you have an account'])
            logging.warning('user had an account')
        elif cid_lawer:
            bot.send_message(cid,texts['you have an account'])
            logging.warning('user had an account')
        else:
            user_steps[cid]='A' 
            bot.send_message(cid,texts['enter name'])
            logging.info('user entered name')
    elif data=='create_lawer': 
        logging.info('user chose create lawer account')
        bot.answer_callback_query(call_id,texts['lawer choosen']) 
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:
            bot.send_message(cid,texts['you have an account'])
            logging.warning('user had an account')
        elif cid_lawer:
            bot.se.nd_message(cid,texts['you have an account'])
            logging.warning('user had an account')
        else:
            user_steps[cid]='I'
            bot.send_message(cid,texts['enter name'])
            logging.info('user entered name')  
    elif data=='appo_lawer_show':
        bot.answer_callback_query(call_id,texts['show appoinment to lawers'])
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:
            bot.send_message(cid,texts['you have not an lawer account'])
            logging.error('user doesnt have an client account')
        elif cid_lawer:
            try:
                lawer_id=cid_lawer['ID_NUMBER']
                id_number_appoinment=get_lawer_id_appoinment(lawer_id)
                if id_number_appoinment:
                    for appo in id_number_appoinment:
                        if not appo:
                            bot.send_message(cid,texts['there is not appoinment to compatible with your id number'])
                            logging.info('lawer user couldnt find an appoinment to compatible ')
                        elif appo:
                            show_text=(
                            f'👤{texts['client information is:']}\n'
                            f'{texts['firstname and lastname:']} {appo['NAME']}\n'
                            f'{texts['phone:']} {appo['PHONE']}\n'
                            f'{texts['appoinmet start hour:']} {appo['START_HOUR']}\n'
                            f'{texts['appoinment end hour:']} {appo['END_HOUR']}\n'
                            f'{texts['appoinment day:']} {appo['DAY']}\n'
                            f'{texts['price of appoinment:']} {appo['PRICE']}\n'
                            f'{texts['case choosen:']} {appo['PARVANDE']}\n') 
                            bot.send_message(cid,show_text)       
                            logging.info('lawer user can see the list of client appoinments')
                else:
                    bot.send_message(cid,texts['there is not appoinment to compatible with your id number'])
                    logging.info('lawer user couldnt find an appoinment to compatible ') 
            except Exception as r:
                print(f'we have error in showing appoinments to lawers:{repr(r)}')        
                logging.info('lawer user can see the list of client appoinments')
        else:
            bot.send_message(cid,texts['you have not an account'])
            logging.error('user doesnt have an account')
    elif data=='show':
        logging.info('user chose show account')
        bot.answer_callback_query(call_id,texts['show account choosen'])
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(texts['show lawer account👤'],callback_data='lawer_show_client'))
            markup.add(InlineKeyboardButton(texts['show client account👤'],callback_data='client_show_client'))
            bot.send_message(cid,texts['choose'],reply_markup=markup)
            logging.info('user can choose show lawer account and show client account')
        elif cid_lawer:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(texts['show lawer account👤'],callback_data='lawer_show_lawer'))
            markup.add(InlineKeyboardButton(texts['show client account👤'],callback_data='client_show_lawer'))
            bot.send_message(cid,texts['choose'],reply_markup=markup)
            logging.info('user can choose show lawer account and show client account')
        else:
            bot.send_message(cid,texts[ 'you have not an account'])
            logging.error('user doesnt have an account')
    if data=='lawer_show_client':
        bot.answer_callback_query(call_id,texts['lawer choosen'])
        bot.send_message(cid,texts['you have not an lawer account'])
        logging.error('user doesnt have an lawer account')  
    elif data=='client_show_client':  
        bot.answer_callback_query(call_id,texts['client choosen'])
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:
            try:
                show_text=(
                    f'👤{texts['your information is:']}\n'
                    f'{texts['firstname and lastname:']} {cid_client['NAME']}\n'
                    f'{texts['type_of_case:']} {cid_client['PARVANDE']}\n'
                    f'{texts['phone:']} {cid_client['PHONE']}\n'
        )
                bot.send_message(cid,show_text)
                logging.info('client user can see the information of account')
            except Exception as e:
                print(f'we have an error in showing client account:{repr(e)}')
        elif cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        else:
            bot.send_messge(cid,texts['you have not an account'])
            logging.error('user doesnt have an account')
    elif data=='lawer_show_lawer':
        bot.answer_callback_query(call_id,texts['lawer choosen']) 
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            try:
                show_texts=(
            f'👤{texts['your information is:']}\n'
            f'{texts['firstname and lastname:']} {cid_lawer['NAME']}\n'
            f'{texts['resume:']} {cid_lawer['RESUME']}\n'
            f'{texts['phone:']} {cid_lawer['PHONE']}\n'
            f'{texts['case to use:']} {cid_lawer['PARVANDE_TO_USE']}\n')
                bot.send_message(cid,show_texts) 
                logging.info('lawer user can see the information of account')
            except Exception as a:
                print(f'we have an error in showing lawer account:{repr(a)}')
        elif cid_client:
            bot.send_message(cid,texts['you have not an lawer account'])
            logging.error('user doesnt have an lawer account')
        else:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
    elif data=='client_show_lawer':
        bot.answer_callback_query(call_id,texts['client choosen'])
        bot.send_message(cid,texts['you have not an lawer account'])
        logging.error('user doesnt have an lawer account')
    elif data=='delete':
        logging.info('user chose delete account')
        bot.answer_callback_query(call_id,texts['delete account choosen'])
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(texts['yes👍🏻'],callback_data='yes_data_client'))
            markup.add(InlineKeyboardButton(texts['no👎🏻'],callback_data='no_data_client'))
            bot.send_message(cid,texts['do you wanna delete your account?'],reply_markup=markup)  
            logging.info('user can delete the account or dont')  
        elif cid_lawer:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(texts['yes👍🏻'],callback_data='yes_data_lawer'))
            markup.add(InlineKeyboardButton(texts['no👎🏻'],callback_data='no_data_lawer'))
            bot.send_message(cid,texts['do you wanna delete your account?'],reply_markup=markup)
            logging.info('user can delete the account or dont')  
        else:
             bot.send_message(cid,texts['you have not an account'])
             logging.error('user doesnt have an account')
    elif data=='yes_data_client':
        cid_appoinment=get_cid_client_appoinment(cid)
        logging.warning('user wantd to delete the account')
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        try:
            if cid_appoinment:
                bot.answer_callback_query(call_id,texts['you wanted to delete your account'])
                bot.send_message(cid,texts['for deleting an account with appoinment you have to delete appoinment first❗️']) 
            elif not cid_appoinment:
                if cid_client:
                    delete_client_data(cid) 
                    bot.answer_callback_query(call_id,texts['you have been deleted your account']) 
                    logging.critical('user deleted the account')
                elif cid_lawer:
                    bot.send_message(cid,texts['you have not an client account'])
                    logging.error('user doesnt have an client account')
                else:
                    bot.send_message(cid,texts['you have not an account'])
                    logging.error('user doesnt have an account')
        except Exception as s:
            print(f'we habe an error in deleting client account{repr(s)}')
    elif data=='no_data_client':
        logging.info('user doesnt want to delete the account')
        cid_client=get_cid_client(cid)
        cid_lawer=get_cid_lawer(cid)
        if cid_client:  
            bot.answer_callback_query(call_id,texts['you have not been deleted your account']) 
            logging.info('user account didnt delete')
        elif cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        else:
            bot.send_message(cid,texts['you have not an account'])
            logging.error('user doesnt have an account')
    elif data=='yes_data_lawer':
        try:
            logging.warning('user wanted to delete the account')
            cid_lawer=get_cid_lawer(cid)
            cid_client=get_cid_client(cid)
            if cid_lawer:
                lawer_id=cid_lawer['ID_NUMBER']
                id_number_appoinment=get_lawer_id_appoinment(lawer_id)
                if id_number_appoinment:
                    for appo in id_number_appoinment:
                        if not appo:
                            delete_lawer_data(cid) 
                            bot.answer_callback_query(call_id,texts['you have been deleted your account']) 
                            logging.critical('user deleted the account')
                        elif appo:
                            bot.send_message(cid,texts['for deleting an account with appoinment client have to delete his appoinment first'])
                            bot.answer_callback_query(call_id,texts['you account has not been deleted'])
                            logging.warning('user wanted to delete the account')  
                else:
                    delete_lawer_data(cid) 
                    bot.answer_callback_query(call_id,texts['you have been deleted your account']) 
                    logging.critical('user deleted the account') 
            elif cid_client:
                bot.send_message(cid,texts['you have not an account'])
                logging.error('user doesnt have an account')
            else:
                bot.send_message(cid,texts['you have not an account'])
                logging.error('user doesnt have an account')
        except Exception as o:
            print(f'we have error in deletig lawer account{repr(o)}')
    elif data=='no_data_lawer':
        logging.info('user doesnt want to delete the account')
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.answer_callback_query(call_id,texts['you have not been deleted your account']) 
            logging.info('user account didnt delete')
        elif cid_client:
            bot.send_message(cid,texts['you have not an lawer account'])
            logging.error('user doesnt have an lawer account')
        else:        
            bot.send_message(cid,texts['you have not an account'])
            logging.error('user doesnt have an account')
    elif data=='make_appo':
        logging.info('user chose make an appoinment')
        bot.answer_callback_query(call_id,texts['reservasion appoinment choosen'])
        cid_lawer=get_cid_lawer(cid)
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])  
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(texts['show_lawers'],callback_data='lawers_list'))
            bot.send_message(cid,texts['you can see the lawers account:'],reply_markup=markup)
        elif cid_appoinment:
            bot.send_message(cid,texts['you reverved an appoinment'])
            logging.error('user has an appoinment') 
    elif data=='lawers_list':
        logging.info('user can see the list of lawers')
        bot.answer_callback_query(call_id,texts['show lawers list choosen'])
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            data_lawer=get_table_lawer()
            get_cid=get_cid_client(cid)
            parvande=get_cid['PARVANDE']
            user_appo[cid]['parvande']=parvande
            parvande=user_appo[cid]['parvande']
            logging.info('the case the chose by client added to user_appo')
            client_cid=get_cid['CID']
            user_appo[cid]['client_cid']=client_cid
            client_cid=user_appo[cid]['client_cid']
            logging.info('the cid of client added to make_appo')
            info_lawer=get_parvande_lawer(parvande)
            if info_lawer:
                for info in info_lawer: 
                    if not info:
                        bot.send_message(cid,texts['there is no lawer to compatible with your case'])
                        logging.warning('user couldnt find a lawer that can match with his case') 
                    elif info:
                        show_text=(
                    f'👤{texts['the information of lawer:']}\n'
                    f'{texts['id:']} {info['ID_NUMBER']}\n'
                    f'{texts['firstname and lastname:']} {info['NAME']}\n'
                    f'{texts['resume:']} {info['RESUME']}\n'
                    f'{texts['phone:']} {info['PHONE']}\n'
                    f'{texts['case to use:']} {info['PARVANDE_TO_USE']}\n')          
                        bot.send_message(cid,show_text)
                        logging.info('user saw the lawers list')
                        bot.send_message(cid,texts['please type the id number of lawer:'])
                        user_steps[cid]='Z'
                        logging.info('user entered the user if of choosen lawer') 
            else:
                bot.send_message(cid,texts['there is no lawer to compatible with your case'])
                logging.warning('user couldnt find a lawer that can match with his case') 
        elif cid_appoinment:
            bot.send_message(cid,texts['you reverved an appoinment'])
            logging.error('user has an appoinment')
    elif data.startswith('day'):
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        day=data.split('_')[-1]
        bot.answer_callback_query(call_id,f'{day} {texts['choosen']}')
        day=data.split('_')[-1]
        user_appo[cid]['day']=day
        day=user_appo[cid]['day']
        logging.info('the day that user chose added to user_appo')
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton('9:00',callback_data='hour_9:00'),InlineKeyboardButton('10:00',callback_data='hour_10:00'))
            markup.add(InlineKeyboardButton('11:00',callback_data='hour_11:00'),InlineKeyboardButton('12:00',callback_data='hour_12:00'))
            markup.add(InlineKeyboardButton('13:00',callback_data='hour_13:00'),InlineKeyboardButton('14:00',callback_data='hour_14:00'))
            markup.add(InlineKeyboardButton('15:00',callback_data='hour_15:00'),InlineKeyboardButton('16:00',callback_data='hour_16:00'))
            markup.add(InlineKeyboardButton('17:00',callback_data='hour_17:00'),InlineKeyboardButton('18:00',callback_data='hour_18:00'))
            markup.add(InlineKeyboardButton('19:00',callback_data='hour_19:00'),InlineKeyboardButton('20:00',callback_data='hour_20:00'))
            bot.send_message(cid,texts['choose the hour'],reply_markup=markup) 
            logging.info('user can chose the hour of appoinment')
        elif cid_appoinment:
            bot.send_message(cid,texts['you reverved an appoinment'])
            logging.error('user has an appoinment')
    elif data.startswith('hour'):
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            try:
                start_hour=data.split('_')[-1]
                bot.answer_callback_query(call_id,f'{texts['hour']} {start_hour}{texts['choosen']}')
                user_appo[cid]['start_hour']=start_hour
                start_hour=user_appo[cid]['start_hour']
                day=user_appo[cid]['day']
                lawer_id=user_appo[cid]['lawer_id']
                day_hour_appo=get_id_day_hour_appo(day,start_hour,lawer_id)
                cid_client=get_cid_client(cid)
                logging.info('the start hour that user chose added to user_appo')
                if day_hour_appo:
                    bot.send_message(cid,texts['this appoinment is taken'])
                    logging.error('user chose and hour that it was already taken')
                else:
                    markup=gen_time(int(time))
                    text=gen_text(int(time))
                    bot.send_message(cid,text,reply_markup=markup)
                    cid_lawer=get_cid_lawer(cid)
            except Exception as b:
                print(f'we have an error in hour caluculation:{repr(b)}')
        elif cid_appoinment:
            bot.send_message(cid,texts['you reverved an appoinment'])
            logging.error('user has an appoinment')
    elif data.startswith('change'):
        _,time=data.split('_')
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            try:
                if 60>=int(time)>=15:
                    new_markup=gen_time(int(time))
                    new_message=gen_text(int(time))
                    bot.edit_message_text(new_message,cid,mid)
                    bot.edit_message_reply_markup(cid,mid,reply_markup=new_markup)
                else:
                    bot.send_message(cid,texts['choose the right time'])
                    logging.error('user didnt chose a right time')
            except Exception as c:
                print(f'we have an error in editing time message:{repr(c)}')
            logging.warning('the price of the appoinment changed')
            logging.info('user can change the time of the appoinment')
        elif cid_appoinment:
            bot.send_message(cid,texts['you reverved an appoinment'])
            logging.error('user has an appoinment')
    elif data=='add_t':
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            try:
                start_hour=user_appo[cid]['start_hour']
                end_hour=start_hour.replace('00',str(time))
                user_appo[cid]['end_hour']=end_hour
                price=int(time)/5*40
                end_hour=user_appo[cid]['end_hour']
                logging.info('user end time added to user_appo')
                user_appo[cid]['price']=price
                price=user_appo[cid]['price']
            except Exception as d:
                print(f'we have an error in adding time to user_appo:{repr(d)}')
            logging.info('user price added to user_appo')
            bot.answer_callback_query(call_id,texts['your appoinment reserved'])
            logging.info('user selected time added to user_appo')
            try:
                name=user_appo[cid]['name']
                phone=user_appo[cid]['phone']
                lawer_id=user_appo[cid]['lawer_id']
                client_cid=user_appo[cid]['client_cid']
                parvande=user_appo[cid]['parvande']
                start_hour=user_appo[cid]['start_hour']
                day=user_appo[cid]['day']
                end_hour=user_appo[cid]['end_hour']
                price=user_appo[cid]['price']
                lawer_name=user_appo[cid]['lawer_name']
                insert_appoinment_table(name,phone,lawer_id,client_cid,parvande,day,start_hour,end_hour,price,lawer_name)
                bot.send_message(cid,texts['your appoinment registered successfully'])
            except Exception as h:
                print(f'we have error in adding appoinment in database:{repr(h)}')
            logging.info('the information of appoinment added to database')
        elif cid_appoinment:
            bot.send_message(cid,texts['you reverved an appoinment'])
            logging.error('user has an appoinment')
    elif data=='show_appo':
        logging.info('user chose show appoinment')
        bot.answer_callback_query(call_id,texts['show appoinment choosen'])
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            bot.send_message(cid,texts['you have no reserved appoinment'])
            logging.error('user has no appoinment')
        elif cid_appoinment:
            try:
                show_text=(
                f'👤{texts['your information is:']}\n'
                f'{texts['firstname and lastname:']} {cid_appoinment['NAME']}\n'
                f'{texts['phone:']} {cid_appoinment['PHONE']}\n'
                f'{texts['appoinmet start hour:']} {cid_appoinment['START_HOUR']}\n'
                f'{texts['appoinment end hour:']} {cid_appoinment['END_HOUR']}\n'
                f'{texts['appoinment day:']} {cid_appoinment['DAY']}\n'
                f'{texts['price of appoinment:']} {cid_appoinment['PRICE']}\n'
                f'{texts['case choosen:']} {cid_appoinment['PARVANDE']}\n'
                f'{texts['firstname and lastname of lawer:']} {cid_appoinment['LAWER_NAME']}'
                )   
                bot.send_message(cid,show_text)     
                logging.info('client user can see the appoinment')  
            except Exception as g:
                print(f'we have error in showing appoinment:{repr(g)}')         
    elif data=='delete_appo':
        logging.info('user wants to delete the appoinment')
        bot.answer_callback_query(call_id,texts['delete appoinment choosen'])
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            bot.send_message(cid,texts['you have no reserved appoinment'])
            logging.error('user doesnt have any appoinment')
        elif cid_appoinment:
            markup=InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(texts['yes👍🏻'],callback_data='yes_appo'))
            markup.add(InlineKeyboardButton(texts['no👎🏻'],callback_data='no_appo'))
            bot.send_message(cid,texts['do you wanna delete your appoinment?'],reply_markup=markup)
            logging.info('user can choose delete appoinment or not')  
    elif data=='yes_appo':
        logging.warning('user wants to delete the appoinment')
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            bot.send_message(cid,texts['you have no reserved appoinment'])
            logging.error('user doesnt have any appoinment')
        elif cid_appoinment:
            delete_appoinment_data(cid)
            bot.answer_callback_query(call_id,texts['your appoinment deleted'])
    elif data=='no_appo':
        logging.info('user doesnt want to delete the appoinment')
        cid_appoinment=get_cid_client_appoinment(cid)
        cid_lawer=get_cid_lawer(cid)
        cid_client=get_cid_client(cid)
        if cid_lawer:
            bot.send_message(cid,texts['you have not an client account'])
            logging.error('user doesnt have an client account')
        elif not cid_client:
            bot.send_message(cid,texts['you have not an account']) 
            logging.error('user doesnt have an account')
        elif not cid_appoinment:
            bot.send_message(cid,texts['you have no reserved appoinment'])
            logging.error('user doesnt have any appoinment')
        elif cid_appoinment:
            bot.answer_callback_query(call_id,texts['your appoinment didnt delete'])
            logging.info('user appoinment didnt delete')
    elif data=='use_guide':
        logging.info('user chose using guide')
        bot.answer_callback_query(call_id,texts['using guide choosen']) 
        text = """
⚖️ به ربات وکالت خوش آمدید.

در این ربات می‌توانید با ساخت حساب کاربری، برای مشاوره با وکلای مورد نظر خود نوبت رزرو کنید.

نحوه ساخت حساب کاربری:

1- دکمه «اکانت» را انتخاب کنید.
2- از بین گزینه‌های نمایش داده شده، «ساخت اکانت کاربری» را انتخاب کنید.
3- اگر قصد دارید به عنوان موکل ثبت‌نام کنید، گزینه «ساخت اکانت موکل» و اگر قصد دارید به عنوان وکیل ثبت‌نام کنید، گزینه «ساخت اکانت وکیل» را انتخاب کنید.
4- اطلاعات خواسته شده را به ترتیب و به درستی وارد کنید. شماره تلفن همراه باید 11 رقمی باشد. همچنین برای نوع پرونده، یکی از موارد پیشنهادی را وارد کنید.
5- پس از تکمیل مراحل، حساب کاربری شما ایجاد می‌شود. با انتخاب «نمایش اکانت» می‌توانید اطلاعات خود را مشاهده کنید و با انتخاب «حذف اکانت» حساب خود را حذف کرده و مجدداً ثبت‌نام کنید.

"""
        text2="""
نحوه رزرو نوبت:

1- دکمه «نوبت» را انتخاب کنید. توجه داشته باشید که وکلا نمی‌توانند نوبت رزرو کنند و فقط موکلان امکان رزرو نوبت دارند.
2- یکی از روزهای موجود را انتخاب کنید. نوبت‌های هر هفته پس از پایان هفته حذف شده و نوبت‌های جدید ثبت می‌شوند.
3- پس از انتخاب روز، ساعت مورد نظر خود را انتخاب کنید.
4- مدت زمان مشاوره را مشخص کنید. مدت زمان مشاوره باید بین 15 دقیقه تا 1 ساعت باشد. با افزایش مدت زمان مشاوره، هزینه آن نیز افزایش می‌یابد.
5- با انتخاب گزینه «نمایش وکیل‌ها»، می‌توانید وکلای مرتبط با پرونده خود را مشاهده کنید.
6- پس از انتخاب وکیل، شناسه کاربری (ID) وکیل مورد نظر را وارد کنید به انگلیسی.

توجه: اگر وکیل مناسبی برای نوع پرونده شما وجود نداشته باشد، امکان رزرو نوبت وجود نخواهد داشت.

توجه: شناسه کاربری وکلا هیچ ارتباطی با اطلاعات شخصی آن‌ها ندارد.

7- پس از وارد کردن شناسه وکیل، نوبت شما ثبت می‌شود. سپس می‌توانید با انتخاب «نمایش نوبت»، اطلاعات نوبت خود را مشاهده یا در صورت نیاز آن را حذف کنید.

با تشکر از توجه شما.
"""
        bot.send_message(cid,text)
        bot.send_message(cid,text2)
        logging.info('user saw the guide')
    elif data=='info_case':
        logging.info('user chose information about cases')
        bot.answer_callback_query(call_id,texts['information about cases choosen']) 
        text="""
1-پرونده‌های حقوقی (مدنی)⚖️

پرونده‌های حقوقی به اختلافات بین اشخاص حقیقی یا حقوقی مربوط می‌شود که جنبه جرم ندارند و معمولاً برای احقاق حق یا جبران خسارت مطرح می‌شوند.

نمونه‌ها:

مطالبه وجه و طلب
الزام به انجام تعهد
فسخ قرارداد
مطالبه خسارت
دعاوی ملکی (تخلیه، خلع ید، رفع مزاحمت و …)
ارث و وصیت

هدف: احقاق حق، اجرای تعهد یا جبران خسارت.

⸻

2- پرونده‌های کیفری⚖️

پرونده‌های کیفری مربوط به اعمالی هستند که قانون آن‌ها را جرم شناخته و برای آن‌ها مجازات تعیین کرده است.

نمونه‌ها:

سرقت
کلاهبرداری
خیانت در امانت
جعل و استفاده از سند مجعول
ضرب و جرح
تهدید و توهین
جرایم رایانه‌ای

هدف: تعقیب مجرم، اجرای مجازات و حمایت از نظم عمومی.

⸻

3- پرونده‌های خانوادگی⚖️

این پرونده‌ها به روابط خانوادگی و مسائل ناشی از ازدواج و فرزندان مربوط می‌شوند.

نمونه‌ها:

طلاق توافقی
طلاق به درخواست زن یا مرد
مطالبه مهریه
نفقه
حضانت فرزند
ملاقات فرزند
تمکین
اثبات یا نفی نسب

هدف: حل اختلافات خانوادگی و تعیین حقوق و تکالیف اعضای خانواده.

⸻

4-پرونده‌های تجاری⚖️

پرونده‌های تجاری به فعالیت‌های بازرگانی، شرکت‌ها و روابط تجاری بین اشخاص و کسب‌وکارها مربوط می‌شوند.

نمونه‌ها:

اختلاف بین شرکا
دعاوی شرکت‌های تجاری
مطالبه مطالبات تجاری
اختلافات ناشی از قراردادهای بازرگانی
ورشکستگی
چک و سفته تجاری
نمایندگی‌ها و توزیع کالا
داوری و حل اختلافات تجاری

هدف: حفظ حقوق تجار و شرکت‌ها و حل اختلافات ناشی از فعالیت‌های اقتصادی و بازرگانی
        """
        bot.send_message(cid,text)
        logging.info('user saw the information about cases')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'Z')
def lawer_exist(message):
    cid = message.chat.id
    number=message.text
    lawer_number=get_id_number_lawer(number)
    cid_client=get_cid_client(cid)
    cid_lawer=get_cid_lawer(cid)
    if not lawer_number:
        bot.send_message(cid,texts['there is no lawer with this id number please check again'])
        logging.error('the user entered the wrong id number')
    elif cid_client:
        name=cid_client['NAME']
        user_appo[cid]['name']=name
        phone=cid_client['PHONE']
        user_appo[cid]['phone']=phone
        markup=InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(texts['saturday'],callback_data=f'day_{texts['saturday']}'),InlineKeyboardButton(texts['sunday'],callback_data=f'day_{texts['sunday']}'))
        markup.add(InlineKeyboardButton(texts['monday'],callback_data=f'day_{texts['monday']}'),InlineKeyboardButton(texts['tuesday'],callback_data=f'day_{texts['tuesday']}'))
        markup.add(InlineKeyboardButton(texts['wednesday'],callback_data=f'day_{texts['wednesday']}'),InlineKeyboardButton(texts['thursday'],callback_data=f'day_{texts['thursday']}'))
        markup.add(InlineKeyboardButton(texts['friday'],callback_data=f'day_{texts['friday']}'))
        bot.send_message(cid,texts['choose the weekday'],reply_markup=markup)
        logging.info('user can chose the day of the appoinment')
        if lawer_number:
            lawer_name=lawer_number['NAME']
            user_appo[cid]['lawer_name']=lawer_name
            lawer_id=lawer_number['ID_NUMBER']
            user_appo[cid]['lawer_id']=lawer_id
            logging.info('the id of lawer added to user_appo')
    elif cid_lawer:
        bot.send_message(cid,texts['you have not an client account'])
        logging.error('user doesnt have an client account')
    else:
        bot.send_message(cid,texts['you have not an account'])
        logging.error('user doesnt have an account')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'A')
def info_receiver(message):
    cid = message.chat.id
    name=message.text
    user_client[cid]['name']=name
    logging.info('the name of client added to user_client')
    bot.send_message(cid,texts['choose the type of case(criminal,civil,family law,commercial)'])
    user_steps[cid]='B'
    logging.info(' client user chosed the type pf case')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'B')
def info_receiver(message):
    cid = message.chat.id
    parvande=message.text
    if parvande==texts['civil'] or parvande==texts['criminal']  or parvande== texts['commercial']  or parvande== texts['family law']: 
        user_client[cid]['parvande']=parvande
        logging.info('the type of case added to user_client')
        bot.send_message(cid,texts['enter phone:'])
        user_steps[cid]='C'
        logging.info('client user entered the phone')
    else:
        bot.send_message(cid,texts['Please select the file name from the options in parentheses and try creating the account again❗️'])
        logging.error('client user entered wrong type of case')
        user_steps[cid]='B'
        logging.info('client user tried again to enter type of case')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'C')
def info_receiver(message):
    cid = message.chat.id
    phone=message.text
    if len(phone)==11 :
        try:
            user_client[cid]['phone']=phone
            bot.send_message(cid,texts['Information was recorded'])
            name=user_client[cid]['name']
            parvande=user_client[cid]['parvande']
            phone=user_client[cid]['phone']
            insert_client_data(cid,name,parvande,phone)
        except Exception as k:
            print(f'we have an error in adding client account:{repr(k)}')
        logging.info('the personal information of client added to database')
    else:
        bot.send_message(cid,texts['Phone number must be 11 digits and number❗️Try again:'])
        logging.error('client user entered wrong phone number')
        user_steps[cid]='C'
        logging.info('client user tried again to enter phone number')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'I')
def info_receiver(message):
    cid = message.chat.id
    name=message.text
    user_lawer[cid]['name']=name
    logging.info('name of lawer added to user_lawer')
    bot.send_message(cid,texts['enter your resume:'])
    user_steps[cid]='E'
    logging.info('lawer user entered resume')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'E')
def info_receiver(message):
    cid = message.chat.id
    resume=message.text
    user_lawer[cid]['resume']=resume
    logging.info('resume of lawer added to user_lawer')
    bot.send_message(cid,texts['choose the executive type of case(criminal,civil,family law,commercial)'])
    user_steps[cid]='F'
    logging.info('lawer user entered executive type of case')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'F')
def info_receiver(message):
    cid = message.chat.id
    parvande_to_use=message.text
    if parvande_to_use==texts['civil'] or parvande_to_use==texts['criminal']  or parvande_to_use== texts['commercial']  or parvande_to_use== texts['family law']: 
        user_lawer[cid]['parvande_to_use']=parvande_to_use
        logging.info('executive case of lawer added to user_lawer')
        bot.send_message(cid,texts['enter phone:'])
        user_steps[cid]='G'
        logging.info('user entered phone number')
    else:
        bot.send_message(cid,texts['Please select the file name from the options in parentheses and try creating the account again❗️'])
        logging.error('lawer user entered wrong type of case')
        user_steps[cid]='F'
        logging.info('lawer user tried again to enter type of case')
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'G')
def info_receiver(message):
    cid = message.chat.id
    phone=message.text
    if len(phone)==11:
        try:
            user_lawer[cid]['phone']=phone
            logging.info('phone number of lawer added to user_lawer')
            name=user_lawer[cid]['name']       
            resume=user_lawer[cid]['resume']
            parvande_to_use=user_lawer[cid]['parvande_to_use']
            phone=user_lawer[cid]['phone']
            insert_lawer_data(cid,name,resume,parvande_to_use,phone)
            bot.send_message(cid,texts['Information was recorded'])
        except Exception as j:
            print(f'we have an error in adding lawer account to database:{repr(j)}')
            logging.info('the personal information of lawer added to database')
    else:
        bot.send_message(cid,texts['Phone number must be 11 digits and number❗️Try again:'])
        logging.error('lawer user entered wrong phone number')
        user_steps[cid]='G'
        logging.info('lawer user tried again to enter phone number')
@bot.message_handler(commands=['help'])    
def help_handler(message):
    cid=message.chat.id
    text=f'{texts['if you have any problem or needs you can be in touch with👥:']} [پشتیبانی](https://web.bale.ai/chat?uid=1669612927)' 
    bot.send_message(cid,text,parse_mode='MarkdownV2')  
    logging.info('the help message was sent for the user')
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)     
bot.infinity_polling()