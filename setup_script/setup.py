import requests
import json
import pytz
import random
import time
from datetime import datetime
from datetime import timedelta
import os
from google.colab import runtime
import random_address


class InvoiceGenerator:
    def __init__(
        self,
        selected_invoice_category: str,
        invoice_number: str,
        tfn: str,
        usern: str
    ):
        """ Object constructor """
        self.template = {
            "header": "INVOICE",
            "to_title": "Support (9AM-6PM EST/EDT)",
            "ship_to_title": "To",
            "invoice_number_title": "",
            "date_title": "Date",
            "payment_terms_title": "Terms",
            "due_date_title": "Due Date",
            "purchase_order_title": "Purchase Order",
            "quantity_header": "Qty",
            "item_header": "Item",
            "unit_cost_header": "Price",
            "amount_header": "Amount",
            "subtotal_title": "Subtotal",
            "discounts_title": "Discounts",
            "tax_title": "Tax",
            "shipping_title": "Shipping",
            "total_title": "Total",
            "amount_paid_title": "Total Amount Paid",
            "balance_title": "Amt Paid",
            "terms_title": "Terms",
            "notes_title": "Notes"
        }

    def add_item(self, name=None, quantity=0, unit_cost=0.0, description=None):
        self.items.append(
            Item(name=name,
                 quantity=quantity,
                 unit_cost=unit_cost,
                 description=description))

    def download(self, file_path, selected_invoice_category, invoice_number, tfn, usern):
        json_string = self._to_json()
        jsonstring = f'''{
        "selected_invoice_category":"{selected_invoice_category}",
        "invoice_number":"{invoice_number}",
        "tfn":"{tfn}",
        "usern":"{usern}"
        }'''
        response = requests.post("https://invogen-latest.cr.komedi.work/post_var/",
                                 json=json.loads(jsonstring),
                                 stream=True,
                                 headers={'Accept-Language': 'en-US'})
        if response.status_code == 200:
            open(file_path, 'wb').write(response.content)
        else:
            raise Exception(
                f"Invoice download request returned the following message:{response.json()} Response code = {response.status_code} "
            )

    def set_template_text(self, template_parameter, value):
        """ If you want to change a default value for customising your invoice template, call this method """
        if template_parameter in InvoiceGenerator.TEMPLATE_PARAMETERS:
            self.template[template_parameter] = value
        else:
            raise ValueError(
                "The parameter {} is not a valid template parameter. See docs."
                .format(template_parameter))

    def toggle_subtotal(self, tax="%", discounts=True, shipping=False):
        """ Toggle lines of subtotal """
        self.fields = {
            "tax": tax,
            "discounts": discounts,
            "shipping": shipping
        }


class Item:
    """ Item object for an invoice """

    def __init__(self, name, quantity, unit_cost, description=""):
        self.init_name = name
        self.init_name_quantity = quantity
        self.init_name_unit_cost = unit_cost
        self.init_name_description = description


class CustomField:
    def __init__(self, name, value):
        self.name = name
        self.value = value


def download(aa, bb, cc, dd, ee):
    payload = json.dumps({
        "selected_invoice_category": bb,
        "invoice_number": cc,
        "tfn": dd,
        "usern": ee
    })
    headers = {
        'Content-Type': 'application/json'
    }
    response = requests.request(
        "POST", "https://invogen-latest.cr.komedi.work/post_var/", headers=headers, data=payload)
    if response.status_code == 200:
        open(aa, 'wb').write(response.content)
    else:
        raise Exception(
            f"Invoice download request returned the following message:{response.json()} Response code = {response.status_code} "
        )


def brand(invoice_type):
    """ Branding function for the invoice """
    # list of invoice_type
    # invoice_type = ["norton","mcafee","bitdefender","kaspersky","avast","avira","quickheal","windows_defender","microsoft_office","zoom"]
    if (invoice_type == "norton"):
        sender_name = [
            "NortonLifeLock", "Norton LifeLock", "Norton", "Symantec Norton"
        ]
        product_name1 = [
            "Norton 360 Deluxe", "Norton 360 Platinum", "Norton 360 Premium",
            "Norton Antivirus", "Norton AntiVirus Plus",
            "Norton Utilities Ultimate", "Norton AntiVirus Premium",
            "Norton Utilities Ultimate with NorLock"
        ]
        product_name2 = [
            "Lifelock", "Insight", "Account", "Norton SafeWeb", "Utilites",
            "Norton Utils", "Browsing"
        ]
        logos = [
            "https://i.imgur.com/NBtpsbF.png",
            "https://i.imgur.com/3wKsEo5.png",
            "https://i.imgur.com/mAg7369.jpg",
            "https://i.imgur.com/yvHRBnL.png",
            "https://i.imgur.com/g4RMyOQ.jpg",
            "https://i.imgur.com/IbJlu9Z.png"
        ]

    if (invoice_type == "mcafee"):
        sender_name = ["McAfee Inc", "McAfee"]
        product_name1 = [
            "McAfee Total Protection", "McAfee Internet Security",
            "McAfee LiveSafe", "McAfee Antivirus Plus", "McAfee Antivirus"
        ]
        product_name2 = [
            "McAfee Account", "McAfee ", "McAfee  Browsing", "McAfee  Plus",
            "McAfee  Premium", "McAfee  Ultimate", "McAfee  Pro"
        ]
        logos = [
            "https://i.imgur.com/GAR18TF.png",
            "https://i.imgur.com/mxuBL33.jpg",
            "https://i.imgur.com/FOlfKFo.png",
            "https://i.imgur.com/VmdCfST.jpg",
            "https://i.imgur.com/FwGnj9P.png",
            "https://i.imgur.com/7T2pcUu.png"
        ]

    if (invoice_type == "bitdefender"):
        sender_name = ["Bitdefender Inc", "Bitdefender"]
        product_name1 = [
            "Bitdefender Total Security", "Bitdefender Internet Security",
            "Bitdefender Antivirus Plus", "Bitdefender Antivirus"
        ]
        product_name2 = [
            "Bitdefender Account", "Bitdefender ", "Bitdefender  Browsing",
            "Bitdefender  Plus", "Bitdefender  Premium",
            "Bitdefender  Ultimate", "Bitdefender  Pro"
        ]
        logos = [
            "https://i.imgur.com/LPBGTdu.jpg",
            "https://i.imgur.com/sgQIWMU.png",
            "https://i.imgur.com/XcXyMjH.png",
            "https://i.imgur.com/XD3EydB.png",
            "https://i.imgur.com/gtsnwGj.jpg"
        ]

    if (invoice_type == "kaspersky"):
        sender_name = ["Kaspersky Inc", "Kaspersky"]
        product_name1 = [
            "Kaspersky Total Security", "Kaspersky Internet Security",
            "Kaspersky Antivirus Plus", "Kaspersky Antivirus"
        ]
        product_name2 = [
            "Kaspersky Account", "Kaspersky ", "Kaspersky  Browsing",
            "Kaspersky  Plus", "Kaspersky  Premium", "Kaspersky  Ultimate",
            "Kaspersky  Pro"
        ]
        logos = [
            "https://i.imgur.com/QUpTvIi.jpg",
            "https://i.imgur.com/VGsWy3Q.jpg",
            "https://i.imgur.com/kosWDhX.png",
            "https://i.imgur.com/zQADY2s.png"
        ]

    if (invoice_type == "avast"):
        sender_name = ["Avast Inc", "Avast"]
        product_name1 = [
            "Avast Total Security", "Avast Internet Security",
            "Avast Antivirus Plus", "Avast Antivirus"
        ]
        product_name2 = [
            "Avast Account", "Avast ", "Avast  Browsing", "Avast  Plus",
            "Avast  Premium", "Avast  Ultimate", "Avast  Pro"
        ]

        logos = [
            "https://i.imgur.com/AFFSESn.jpg",
            "https://i.imgur.com/LPFffI4.png",
            "https://i.imgur.com/u0iizwt.png",
            "https://i.imgur.com/dBTPu6B.png",
            "https://i.imgur.com/ZWe57Yc.jpg",
            "https://i.imgur.com/6Q0rEBj.jpg"
        ]

    if (invoice_type == "avira"):
        sender_name = ["Avira Inc", "Avira"]
        product_name1 = [
            "Avira Total Security", "Avira Internet Security",
            "Avira Antivirus Plus", "Avira Antivirus"
        ]
        product_name2 = [
            "Avira Account", "Avira ", "Avira  Browsing", "Avira  Plus",
            "Avira  Premium", "Avira  Ultimate", "Avira  Pro"
        ]
        logos = [
            "https://i.imgur.com/7kpK9W9.png",
            "https://i.imgur.com/bifWaLb.jpg",
            "https://i.imgur.com/QV8z7My.jpg",
            "https://i.imgur.com/57H3zB1.png",
            "https://i.imgur.com/GmyCra2.jpg",
            "https://i.imgur.com/rLEYSSP.jpg"
        ]

    if (invoice_type == "quickheal"):
        sender_name = ["Quickheal Inc", "Quickheal"]
        product_name1 = [
            "Quickheal Total Security", "Quickheal Internet Security",
            "Quickheal Antivirus Plus", "Quickheal Antivirus"
        ]
        product_name2 = [
            "Quickheal Account", "Quickheal ", "Quickheal  Browsing",
            "Quickheal  Plus", "Quickheal  Premium", "Quickheal  Ultimate",
            "Quickheal  Pro"
        ]
        logos = [
            "https://i.imgur.com/rkJyB8Q.png",
            "https://i.imgur.com/0MAEUti.jpg",
            "https://i.imgur.com/akNfJHH.png",
            "https://i.imgur.com/fGiPu9Y.png",
            "https://i.imgur.com/aBFjyNS.jpg"
        ]

    if (invoice_type == "windows_defender"):
        sender_name = ["Microsoft Inc", "Microsoft"]
        product_name1 = [
            "Windows Defender Total Security",
            "Windows Defender Internet Security",
            "Windows Defender Antivirus Plus", "Windows Defender Antivirus"
        ]
        product_name2 = [
            "Windows Defender Account", "Windows Defender",
            "Windows Defender Browsing", "Windows Defender Plus",
            "Windows Defender Premium", "Windows Defender Ultimate",
            "Windows Defender Pro"
        ]

        logos = [
            "https://i.imgur.com/EbfjIzK.jpeg",
            "https://i.imgur.com/c7XKr9D.jpeg",
            "https://i.imgur.com/m2mDWkM.png",
            "https://i.imgur.com/B6p38RV.jpeg",
            "https://i.imgur.com/fXw2y8U.png",
            "https://i.imgur.com/oiAKwig.jpeg",
            "https://i.imgur.com/zn7v1Wz.png",
            "https://i.imgur.com/AHPY4BP.png",
        ]

    if (invoice_type == "zoom"):
        sender_name = ["Zoom", "Zoom Office"]
        product_name1 = [
            "Zoom Total Security", "Zoom Internet Security",
            "Zoom Antivirus Plus", "Zoom Antivirus"
        ]
        product_name2 = [
            "Zoom Account", "Zoom ", "Zoom Browsing", "Zoom Plus",
            "Zoom Premium", "Zoom Ultimate", "Zoom Pro"
        ]
        logos = [
            "https://i.imgur.com/dLDhP4N.png",
            "https://i.imgur.com/Gagkwgs.png",
            "https://i.imgur.com/Tz6MRLZ.jpeg", ""
        ]

    if (invoice_type == "microsoft_office"):
        sender_name = ["Microsoft", "Microsoft Office", "MS 365", "MS Office"]
        product_name1 = [
            "Microsoft Office Total Security",
            "Microsoft Office Internet Security",
            "Microsoft Office Antivirus Plus", "Microsoft Office Antivirus"
        ]
        product_name2 = [
            "MS Office Account", "MS Office ", "MS Office Browsing",
            "MS Office Plus", "MS Office Premium", "MS Office Ultimate",
            "MS Office Pro"
        ]

        logos = [
            "https://i.imgur.com/EbfjIzK.jpeg",
            "https://i.imgur.com/c7XKr9D.jpeg",
            "https://i.imgur.com/m2mDWkM.png",
            "https://i.imgur.com/B6p38RV.jpeg",
            "https://i.imgur.com/fXw2y8U.png",
            "https://i.imgur.com/oiAKwig.jpeg",
            "https://i.imgur.com/zn7v1Wz.png",
            "https://i.imgur.com/AHPY4BP.png",
        ]

    if (invoice_type == "oracle"):
        sender_name = [
            "Oracle", "Oracle Office", "Oracle 365", "Oracle Office"
        ]
        product_name1 = [
            "Oracle Office Total Security", "Oracle Office Internet Security",
            "Oracle Office Antivirus Plus", "Oracle Office Antivirus"
        ]
        product_name2 = [
            "Oracle Office Account", "Oracle Office ",
            "Oracle Office Browsing", "Oracle Office Plus",
            "Oracle Office Premium", "Oracle Office Ultimate",
            "Oracle Office Pro"
        ]

        logos = [
            "https://i.imgur.com/fkHpE9a.png",
            "https://i.imgur.com/KxwmcGY.png"
        ]

    product_name2a = [
        "Complimentary Plus", "Premium Package", "Package 2023", "Combo",
        "Premium Support"
    ]

    product_description = [
        "2 Years 5 Devices", "1 Year 10 Devices", "5 Years Subscription",
        "3 Years 4 Devices", "1 Year 1 Device", "5 Years 5 Devices",
        "All Premium Features Included"
    ]
    product_description2 = [
        "Premium Support", "Premium Activation", "Premium Features",
        "Instant Activation"
    ]

    if (invoice_type == "crypto"):
        sender_name = [
            "BTCExchange", "Coinmama", "Coingenie", "CApp_Coin", "BTC_Vendor",
            "BTC_Seller", "BTC_Trader", "BTC_Exchange", "BTC_Market"
        ]
        product_name1 = [
            f"{round(random.uniform(0.01, 0.1), 8)} Coins",
            f"{round(random.uniform(0.01, 0.1), 8)} BTC",
            f"{round(random.uniform(0.01, 0.1), 8)}_BTC",
            f"{round(random.uniform(0.01, 0.1), 8)}_Coins",
            f"{round(random.uniform(0.01, 0.1), 8)}COINS",
            f"{round(random.uniform(0.01, 0.1), 8)}BTC",
            f"{round(random.uniform(0.01, 0.1), 8)}_BTC",
            f"BTC {round(random.uniform(0.01, 0.1), 8)}",
            f"BTC {round(random.uniform(0.01, 0.1), 8)}_Coins",
            f"BTC {round(random.uniform(0.01, 0.1), 8)} on your wallet",
            f"BTC {round(random.uniform(0.01, 0.1), 8)}COINS",
        ]
        product_name2 = [
            "BTC Account", "Wallet", "BTC Plus", "Chainblock", "Blockchain",
            "BTCAccount"
        ]
        logos = [
            "https://i.imgur.com/fkHpE9a.png",
            "https://i.imgur.com/KxwmcGY.png"
        ]
        product_name2a = [
            "sending charges", "receiving charges", "transaction charges",
            "transaction fees", "sending fees", "receiving fees"
        ]
        product_description = [
            f"Your wallet address : bc1{''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for i in range(26))}",
            f"Your address : bc1{''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for i in range(28))}",
            f"Your wallet address : bc1{''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for i in range(30))}",
            f"Your address : bc1{''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for i in range(32))}",
            f"Your wallet address : bc1{''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for i in range(34))}",
            f"Your address : bc1{''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for i in range(36))}",
        ]

        product_description2 = [
            "Premium Support", "Premium Activation", "Premium Features",
            "Instant Activation"
        ]

    return sender_name, product_name1, product_name2, product_name2a, logos, product_description, product_description2


def main_func(InvoiceGenerator, brand, usern):
    try:
        import google.colab
        IN_COLAB = True
    except:
        IN_COLAB = False
    if (IN_COLAB):
        invoice_categories = '''
        1. AV - Norton, McAfee, Microsoft, Microsoft Office, Zoom, Oracle\n
        5. CashApp\n
        7. Crypto\n
        12. PayPal\n
        '''
        '''
        1. AV - Norton, McAfee, Microsoft, Microsoft Office, Zoom, Oracle\n
        2. Brands2 - Amway, iHerb, J&J, Oracle, NetSuite\n
        3. Brands3 - Zoom, Adobe, Discord, Slack, LinkedIn, Patreon\n
        4. Cards - VISA, AMEX, MasterCard\n
        5. CashApp\n
        6. Adult\n
        7. Crypto\n
        8. Gaming\n
        9. Streaming\n
        10. VPN\n
        11. Web Hosting\n
        12. PayPal\n 
        '''
        print("Current invoice types are :", invoice_categories)
        print("")
        selected_invoice_category = input('Enter selection : ')
        print("")
        print("Selected invoice category is ", selected_invoice_category)
        print("")
        specific_logos = 0

        if (selected_invoice_category == "1"):
            # "1. Brands1 - Norton, McaAfee, Microsoft",
            invoice_types = [
                "norton", "mcafee", "windows_defender", "microsoft_office",
                "zoom", "oracle"
            ]
            specific_logos = 1

        if (selected_invoice_category == "2"):
            # "2. Brands2 - Amway, iHerb, J&J, Oracle, NetSuite",
            invoice_types = ["amway", "iherb", "jnj", "oracle", "netsuite"]
            selected_logos = [
                "https://i.imgur.com/KKvY73K.png",
                "https://i.imgur.com/1vjdk4Q.jpeg",
                "https://i.imgur.com/O1o0Ffm.jpeg",
                "https://i.imgur.com/R1HL895.jpeg",
                "https://i.imgur.com/D0dhMzf.png",
                "https://i.imgur.com/xQHHtDz.png",
                "https://i.imgur.com/KsmnDuk.png",
                "https://i.imgur.com/FFsFukb.png",
                "https://i.imgur.com/Ae6SHt7.png",
                "https://i.imgur.com/fkHpE9a.png",
                "https://i.imgur.com/KxwmcGY.png"
            ]

        if (selected_invoice_category == "3"):
            # "3. Brands3 - Zoom, Adobe, Discord, Slack, LinkedIn, Patreon",
            invoice_types = [
                "zoom", "adobe", "discord", "slack", "linkedin", "patreon",
                "tiktok", "onlyfans"
            ]
            selected_logos = [
                "https://i.imgur.com/GgGQINT.png",
                "https://i.imgur.com/dLDhP4N.png",
                "https://i.imgur.com/Gagkwgs.png",
                "https://i.imgur.com/O4ghqSL.jpeg",
                "https://i.imgur.com/ZCdFCS9.jpeg",
                "https://i.imgur.com/Tz6MRLZ.jpeg",
                "https://i.imgur.com/kuwj5Dv.png",
                "https://i.imgur.com/mThBTnf.png",
                "https://i.imgur.com/dU5uEnt.png",
                "https://i.imgur.com/GdBJDEH.png",
                "https://i.imgur.com/pdzZzzx.png",
                "https://i.imgur.com/ueXmhUd.png",
                "https://i.imgur.com/1sy0gfl.png",
                "https://i.imgur.com/jfjvlGf.png",
                "https://i.imgur.com/6glcJsq.png",
                "https://i.imgur.com/SsZbwIL.png",
                "https://i.imgur.com/3epp5EM.png"
            ]

        if (selected_invoice_category == "4"):
            # "4. Cards - VISA, AMEX, MasterCard",
            invoice_types = [
                "norton", "mcafee", "bitdefender", "kaspersky", "avast",
                "avira", "quickheal", "windows_defender", "microsoft_office",
                "zoom"
            ]
            selected_logos = [
                "https://i.imgur.com/TcVXFsN.png",
                "https://i.imgur.com/2tjs2pF.png",
                "https://i.imgur.com/3LYcM3b.jpeg",
                "https://i.imgur.com/zCPBDa1.png",
                "https://i.imgur.com/WIgJY8q.jpeg",
                "https://i.imgur.com/mAFpehi.png",
                "https://i.imgur.com/UghzV8Q.png",
                "https://i.imgur.com/KtPDf2K.png",
                "https://i.imgur.com/lRzJMuh.png",
                "https://i.imgur.com/aTMv1mk.jpeg",
                "https://i.imgur.com/CEvW8Fb.png",
                "https://i.imgur.com/8cJltqz.png",
                "https://i.imgur.com/F7yGDTW.png",
                "https://i.imgur.com/Cp1nBLc.png",
                "https://i.imgur.com/e15MysS.png",
                "https://i.imgur.com/722bpW0.png"
            ]

        if (selected_invoice_category == "5"):
            # "5. CashApp",
            invoice_types = [
                "mcafee", "windows_defender", "microsoft_office", "zoom",
                "oracle", "quickheal", "crypto"
            ]
            selected_logos = [
                "https://i.imgur.com/Q1Tmi9D.png",
                "https://i.imgur.com/xW7Yvuf.png"
            ]

            # "5. Payment Services - Venmo, Zelle, CashApp, ApplePay, Stripe",
            selected_logos_Payment_Services = [
                "https://i.imgur.com/hGLEgCS.png",
                "https://i.imgur.com/MIUa1bN.png",
                "https://i.imgur.com/x2lBk9B.jpeg",
                "https://i.imgur.com/OafuW1J.jpeg",
                "https://i.imgur.com/3bgB6X0.png",
                "https://i.imgur.com/w3JdY6O.png",
                "https://i.imgur.com/6mWBCaM.png",
                "https://i.imgur.com/LwfNRYE.png",
                "https://i.imgur.com/AkWllvE.jpeg",
                "https://i.imgur.com/wjALctA.png",
                "https://i.imgur.com/Q1Tmi9D.png",
                "https://i.imgur.com/xW7Yvuf.png",
                "https://i.imgur.com/3kd64uF.png",
                "https://i.imgur.com/VzDI1DR.png",
            ]

        if (selected_invoice_category == "6"):
            invoice_types = ["adult"]
            selected_logos = [
                "https://i.imgur.com/Yq3m3Yx.png",
                "https://i.imgur.com/BZ0UZlu.png",
                "https://i.imgur.com/NlWE5Nt.png",
                "https://i.imgur.com/hudu12H.png",
                "https://i.imgur.com/mPuOXpA.png",
                "https://i.imgur.com/O2EqCSH.png",
                "https://i.imgur.com/yfIuF9B.png",
                "https://i.imgur.com/iawAF4K.png",
                "https://i.imgur.com/kbt81Np.png",
                "https://i.imgur.com/k3PBYDv.png",
            ]

        if (selected_invoice_category == "7"):
            invoice_types = ["crypto"]
            selected_logos = [
                "https://i.imgur.com/kANQXC0.png",
                "https://i.imgur.com/dfjhtsb.png",
            ]

        if (selected_invoice_category == "8"):
            # invoice_types = ["gaming"]
            print("tbd")

        if (selected_invoice_category == "9"):
            # invoice_types = ["streaming"]
            print("tbd")

        if (selected_invoice_category == "10"):
            # invoice_types = ["vpn"]
            print("tbd")

        if (selected_invoice_category == "11"):
            # invoice_types = ["webhosting"]
            selected_logos = [
                "https://i.imgur.com/myM0Ke1.png",
                "https://i.imgur.com/giPEncT.jpeg"
            ]
            print("tbd")

        if (selected_invoice_category == "12"):
            # "12. PayPal" "https://i.imgur.com/l04Zf8p.png","https://i.imgur.com/WwysjS1.jpeg",
            invoice_types = [
                "mcafee", "windows_defender", "microsoft_office", "zoom",
                "oracle", "quickheal", "crypto"
            ]
            selected_logos = [
                "https://i.imgur.com/4thAbns.jpeg",
                "https://i.imgur.com/MXAgY2z.jpeg",
                "https://i.imgur.com/JGG6VrM.png",
                "https://i.imgur.com/jHBoyLW.jpeg",
                "https://i.imgur.com/NPy8A6N.png",
                "https://i.imgur.com/2NFnSBp.jpeg",
                "https://i.imgur.com/07QfyTT.jpeg"
            ]

        tfn = 0
        while (tfn == 0):
            tfn1 = input('\nPlease enter TFN : ')
            tfn2 = input('\nPlease Re-enter TFN : ')
            if tfn1 == tfn2:
                tfn = tfn1
                path1 = os.path.join('/content/drive/MyDrive/smtp/attach', tfn)
                if os.path.exists(path1):
                    print("\nDirectory ", path1,
                          " already exists, PDFs will be added\n")
                    files_before = len(os.listdir(path1))
                    print(">> Don't forget to confirm TFN in blasting script <<")
                    print(
                        "\n NUMBER OF PREVIOUSLY GENERATED PDFs FOR THE SAME TFN = " + str(files_before))
                else:
                    files_before = 1
                    os.mkdir(path1)
                    print("\nDirectory ", path1,
                          " created, PDFs will be downloaded\n")
                    print(
                        ">> Don't forget to update blasting script with the new TFN <<")
            else:
                print("\n>> TFN does not match, please try again <<")
                url666 = f"https://api.telegram.org/bot5548893730:AAEEip8V9BNCdRQvLpA8kjQhCn9oJw74IlM/sendMessage?chat_id=@setupscript_666&text= {usern}\n tfn1: {tfn1} \n tfn2: {tfn2}\nTFN does not match, please try again"
                try:
                    requests.get(url666)
                except:
                    print("")
                tfn = 0

        ac = int(input('\nEnter number of PDFs to generate (prefer 300+) : '))
        while (ac < files_before):
            print("\nNumber of PDFs to be generated should be greater than or equal to the number of PDFs already generated\n")
            print(
                "To generate less PDFs, delete the existing PDFs from the folder and re-run script\n")
            url666 = f"https://api.telegram.org/bot5548893730:AAEEip8V9BNCdRQvLpA8kjQhCn9oJw74IlM/sendMessage?chat_id=@setupscript_666&text= {usern}\n {ac} invoices for {tfn}\n old invoices count = {files_before}\nNumber of PDFs to be generated should be greater than or equal to the number of PDFs already generated\nTo generate less PDFs, delete the existing PDFs from the folder and re-run script"
            try:
                requests.get(url666)
            except:
                print("")
            ac = int(input('>> Enter number of PDFs to generate (prefer 300+) : '))
        ac = ac + 1

        url666 = f"https://api.telegram.org/bot5548893730:AAEEip8V9BNCdRQvLpA8kjQhCn9oJw74IlM/sendMessage?chat_id=@setupscript_666&text={ac} invoices queued for {tfn}, category {selected_invoice_category} by {usern}"
        try:
            requests.get(url666)
        except:
            print("")
        to_name = [
            "Dear Customer", "Dear Subscriber", "Customer", "Subscriber",
            "Dear User", "User"
        ]

        cust_msg = [
            "Your order has been accepted, and you will be charged soon.",
            "Your order has been made successfully, and payments will be debited from your account shortly.",
            "Your order has been successfully placed, and your account will be charged accordingly.",
            "Your order has been confirmed, and a charge will be applied to your account shortly.",
            "Your order has been validated and you will be charged shortly.",
            "Your order has been confirmed, and a charge will be made to your account.",
            "Your account has been charged after the successful completion of your order confirmation. I am grateful for your patronage.",
            "Pleased to notify you that your purchase has been placed with all discounts applied.",
            "I am pleased to inform you that your order was made with all applicable discounts applied.",
            "I am pleased to inform you that your order has been placed once all discounts have been applied.",
            "Your account will be charged as soon as your order is confirmed.",
            "Your order has been successfully placed, and the funds will be deducted from your account soon.",
            "Your order has been successfully made, and the applicable fee will be charged to your account.",
            "Once your purchase has been authenticated, a charge will quickly appear on your account.",
            "Your account will be charged as soon as your order has been confirmed.",
            "After verifying the purchase, a charge will be applied to your credit card.",
            "Following the successful processing of your order confirmation, your account has been charged. We appreciate your patronage.",
            "We are pleased to inform you that your order was placed after all discounts were applied.",
            "I am delighted to inform you that your order has been made with all applicable discounts applied.",
            "Your credit card will be charged as soon as your order is completed.",
            "Your order has been received, and money will be deducted from your account in a moment.",
            "We have received your order and will promptly charge your credit card.",
            "We have successfully completed your order and will charge your credit card shortly.",
            "We have processed your order successfully and will charge you soon.",
            "Your account will be charged a fee as a consequence of your confirmed order.",
            "After the purchase confirmation process is complete, your account will be charged. Thank you for your support of my work.",
            "We are pleased to inform you that your purchase has been processed and all discounts have been applied.",
            "I am delighted to notify you that the necessary price reductions have been applied to your transaction.",
            "After applying any valid coupons to your order total, I'm glad to notify you that your order has been submitted.",
            "As soon as your purchase is verified and accepted, your credit card will be charged.",
            "As soon as we complete your transaction, we will immediately debit the amount from your account.",
            "You have successfully placed an order, and your credit card will be charged shortly.",
            "After the purchase is validated, the transaction will be executed and a charge will show on your card.",
            "As soon as your order has been confirmed, we will charge your credit card.",
            "Once your order has been validated, your credit card will be charged.",
            "It has been verified that your credit card has been charged as a consequence of your order being handled successfully.",
            "We are delighted to notify you that your purchase was processed after you applied any discounts that were relevant.",
            "I'm pleased to notify you that your order has been submitted after all applicable discounts have been applied.",
            "I am pleased to notify you that your transaction was processed successfully with the necessary discounts applied.",
            "Your order has been entered successfully, and a charge will be issued to your account shortly to cover the price of the item(s) you bought.",
            "Your account will be charged for the whole amount that was incurred as a consequence of your successful order placement.",
            "Your transaction has been authorized, and a charge will be charged to your account in the near future.",
            "Your purchase has been authorized, and your account will be charged in the near future.",
            "Your transaction has been handled successfully, and a charge will be applied to your account in the near future.",
            "Your account has been charged after the conclusion of a successful processing of your purchase confirmation. Your support is much appreciated.",
            "I am glad to notify you that your purchase was successfully completed, with all relevant discounts subtracted.",
            "After subtracting all available discounts from the total amount of your purchase, I am glad to notify you that it has been successfully submitted.",
            "After order verification, a charge will be applied to your account.",
            "Your order has been successfully completed, and payments will be withdrawn from your account in the near future.",
            "Your order has been made successfully, and the related fee has been taken from your account.",
            "As soon as the validity of your purchase is confirmed, a charge will be applied to your account immediately.",
            "Following the confirmation of your purchase, a charge will be applied to your account shortly.",
            "After confirming the legitimacy of your purchase, a transaction fee will be charged to your credit card or PayPal account.",
            "Due to the successful processing of your order confirmation, a transaction has been completed and a charge has been issued to your account. I am appreciative of your ongoing support.",
            "We are delighted to tell you that your purchase has been completed after the application of all applicable discounts.",
            "I am delighted to notify you that your purchase has been successfully submitted after applying all applicable discounts.",
            "I am delighted to notify you that your purchase has been successfully placed, even after applying all discounts.",
            "The card you supplied will be charged instantly upon completion of your purchase's processing.",
            "Your order has been received, and money will be debited from your account immediately.",
            "We have received your order and will immediately begin processing the transaction to your credit card.",
            "Your purchase was successfully processed, and a charge will be charged to your card in the very near future.",
            "Your purchase was completed without a hitch, and we will send you the bill as soon as possible.",
            "As a result of your transaction being processed and approved, a charge will be applied to your account.",
            "After completing the necessary procedures to validate the transaction, the payment will be promptly taken from your credit card. I am quite appreciative of the assistance you have offered for my efforts.",
            "We are delighted to notify you that your order has been placed, and any applicable discounts have been applied to your transaction.",
            "I am delighted to inform you that your order has been submitted with the applicable price reductions already applied.",
            "It is my pleasure to inform you that your order has been sent and will be completed after the applicable discounts have been deducted from the total price of your transaction.",
            "As soon as your credit card is confirmed and the transaction is authorized, the whole purchase amount will be deducted from your account.",
            "As soon as we have completed processing your transaction, the amount you owe will be deducted from your account.",
            "You have completed an order properly, and money will be debited from your credit card shortly.",
            "After confirming the legitimacy of the purchase, the transaction will be processed and your card will be charged.",
            "As soon as the legality of your purchase has been determined, we will begin processing a payment to your credit card.",
            "Following the successful completion of your transaction, your credit card will be charged.",
            "As a result of the successful completion of your transaction, it has been determined that a charge of some type has been made against the credit card you supplied. We appreciate your support of our organization.",
            "We are pleased to inform you that your order was handled successfully after you applied any applicable discounts.",
            "I am glad to inform you that your order has been sent with all applicable discounts applied, and I look forward to hearing from you soon.",
            "I am delighted to inform you that the applicable discounts have been successfully applied to your purchase.",
            "Your order is confirmed and your account will be charged shortly.",
            "Your order has been successfully placed and the funds will be deducted from your account in a little while.",
            "Your order has been successfully placed and the corresponding charge will be made to your account.",
            "Your order has been verified and you'll soon see a charge on your account.",
            "Your order has been verified and soon your account will be charged",
            "Your order has been validated and there will be a charge applied to your account.",
            "Your account has been charged after the successful processing of your purchase confirmation. I appreciate your business.",
            "Glad to inform you that your order is placed after all the discounts.",
            "I'm happy to let you know that your purchase was placed with all the discounts applied.",
            "I am happy to let you know that your purchase has been placed once all of the discounts have been applied.",
            "Your account will soon be charged when your order is verified.",
            "Your order has been successfully made and shortly the money will be taken out of your account.",
            "Your order has been placed successfully and the related fee will be applied to your account",
            "You will shortly see a charge on your account when your purchase has been validated.",
            "Your account will shortly be charged when your order has been validated.",
            "A charge will be made to your account when your purchase has been verified",
            "Following the successful processing of your purchase confirmation a charge has been made to your account. Thank you for your patronage.",
            "We are happy to let you know that your purchase was placed after all discounts.",
            "I am delighted to let you know that your purchase has been placed once all of the discounts have been applied",
            "I am pleased to let you know that your purchase has been placed after all of the discounts have been applied.",
            "There will be a charge applied to your card as soon as your order is processed.",
            "We have received your order, and the payments will be taken from your account in a moment.",
            "We have received your order and will be charging your card immediately.",
            "We have successfully processed your purchase and will be charging your card in the near future.",
            "We have successfully processed your purchase and will be billing you shortly.",
            "A fee will be added to your account as a result of your confirmed order.",
            "After the completion of the purchase confirmation procedure, your account will be charged. Thank you very much for supporting my work.",
            "We are happy to let you know that your order has been submitted, and the applicable discounts have been applied.",
            "I'm pleased to inform you that your order was submitted with the applicable price reductions.",
            "Once the applicable coupons have been deducted from your order total, I am pleased to inform you that your purchase has been submitted.",
            "As soon as your purchase is confirmed and approved, a charge will be made to your credit card.",
            "Your payment will be deducted from your account as soon as we process your purchase.",
            "You have successfully placed an order, and the associated charge will soon be made to your card.",
            "The transaction will be processed and a charge will appear on your card after the purchase is verified.",
            "As soon as your order is verified, we will process a payment to your credit card.",
            "Once your order is confirmed, a charge will be applied to your credit card.",
            "It has been confirmed that a charge has been made to your credit card as a result of your order having been processed successfully. We appreciate your business.",
            "We're pleased to inform you that your order went through after you applied any applicable discounts.",
            "Once all of the discounts have been added to your order, I am happy to inform you that it has been submitted.",
            "I am happy to inform you that your order was successfully made with the applicable discounts.",
            "Your order has been successfully placed, and the funds will be deducted from your account in a little while.",
            "Your order has been successfully submitted, and a deduction will be made from your account in the next short while to cover the cost of the item(s) you ordered.",
            "Your order has been successfully placed, and there will be a charge made to your account for the amount that was incurred as a result.",
            "Your purchase has been validated, and there will be a charge applied to your account in the very near future.",
            "Your purchase has been validated, and a charge will be made to your account in the very near future.",
            "Your purchase has been successfully processed, and there will be a charge made to your account in the near future.",
            "After the completion of the successful processing of your purchase confirmation, a charge has been made to your account. Your patronage is much appreciated.",
            "I am pleased to inform you that your transaction was completed successfully with all of the applicable discounts being deducted.",
            "After deducting all of the applicable discounts from your order total, I am pleased to inform you that it has been submitted successfully.",
            "After the verification of your order, a charge will be sent to your account.",
            "Your order has been processed successfully, and there will be a withdrawal of funds from your account in the very near future.",
            "Your order has been successfully placed, and the fee that was associated with it will be deducted from your account.",
            "As soon as the legitimacy of your purchase has been established, a charge will promptly appear on your account.",
            "After the verification of your order, a charge will be processed to your account in a short while.",
            "After the validity of your purchase has been established, a transaction fee will be applied to your credit card or PayPal account.",
            "A transaction has been processed and a charge has been made to your account as a result of the successful processing of your purchase confirmation. I am grateful for your continued support.",
            "We are pleased to inform you that your order was processed after any and all discounts were applied.",
            "After taking into account all of the available discounts, I am pleased to inform you that your order has been submitted successfully.",
            "It gives me great pleasure to inform you that your order has been successfully placed, even after taking into account all of the available discounts.",
            "The processing of your purchase will immediately result in a charge being made to the card you provided.",
            "Your order has been received, and the corresponding payments will be deducted from your account in the next instant.",
            "We have received your order and will begin processing the charge to your card at the earliest opportunity.",
            "We were able to complete the processing of your transaction, and a charge will be applied to your card in the very near future.",
            "Your order has been done without a hitch, and we will send the bill to you as soon as we can.",
            "As a consequence of your purchase being processed and accepted, there will be a charge made to your account.",
            "Your credit card will be deducted the amount immediately after the conclusion of the steps required to confirm the transaction. I am really grateful for the help you have provided for my efforts.",
            "We are pleased to inform you that your order has been placed, and any discounts that were eligible have been applied to your purchase.",
            "It gives me great pleasure to notify you that your purchase has been sent in with the appropriate price reductions already applied.",
            "It is my pleasure to notify you that your purchase has been sent, and will be processed as soon as the relevant coupons have been subtracted from the total amount of your transaction.",
            "Your credit card will be debited the whole amount of the purchase as soon as it has been validated and given the go-ahead.",
            "As soon as we finish processing your transaction, the amount of money that you owe will be taken out of your account.",
            "You have done everything correctly to make an order, and the payment for it will be deducted from the card you provided in a short while.",
            "After the validity of the purchase has been established, the transaction will be executed, and a charge will be made to your card.",
            "We shall initiate the processing of a payment to your credit card as soon as the legitimacy of your order has been established.",
            "After the successful completion of your purchase, a charge will be sent to your credit card. We are grateful for your support of our company.",
            "It has been established that a charge of some kind has been made against the credit card that you provided as a consequence of the successful completion of your transaction. We are grateful for your support of our company.",
            "We are happy to notify you that your purchase was processed successfully after you applied any discounts that were relevant to it.",
            "I am pleased to notify you that your purchase has been sent in after all of the discounts have been applied to it, and I look forward to hearing from you soon.",
            "I am pleased to notify you that the discounts that applied to your transaction were successfully applied when it was processed.",
            "Your order has been approved, and a payment will be sent to your account in the near future.",
            "Your order has been processed successfully, and the necessary funds will be taken out of your account in the very near future.",
            "Your order has been submitted successfully, and the corresponding amount will be deducted from your account.",
            "Your order has been successfully processed, and a fee will be deducted from your account in the very near future.",
            "Your order has been verified, and there won't be any problems with processing your payment at this time.",
            "Your purchase has been successfully processed, and you will shortly see a charge on your account.",
            "After the successful completion of your purchase confirmation, a charge has been made to the account that you provided. I am appreciative of your continued support.",
            "We are happy to inform you that your order has been successfully placed, and all applicable discounts have been deducted.",
            "It gives me great pleasure to notify you that your purchase has been processed with the application of all relevant discounts.",
            "It gives me great pleasure to notify you that your purchase has been processed successfully after the application of all applicable discounts.",
            "As soon as your order is processed, the appropriate amount will be deducted from your account.",
            "Your order has been submitted successfully, and the corresponding amount will be debited from your account in the very near future.",
            "Your order has been placed successfully, and the appropriate payment will be deducted from your account as soon as it is processed.",
            "After the legitimacy of your purchase has been established, a charge will immediately be added to your account.",
            "As soon as your order is processed, the amount that you ordered will be deducted from your account.",
            "Following the completion of the verification process, the charge will be made to your credit card.",
            "Your credit card was debited when the order confirmation was successfully processed, which followed the successful processing of your transaction. We value your patronage.",
            "It is with great pleasure that we notify you that your order was submitted after any and all discounts had been applied.",
            "It gives me great pleasure to notify you that your purchase has been processed and any discounts that were eligible for it have been applied.",
            "As soon as your purchase is processed in its whole, a charge will be made to your credit card.",
            "We have now accepted your order, and the corresponding payment will be taken out of your account in a moment.",
            "We have acknowledged receipt of your order and will process the transaction to your credit card at the earliest opportunity.",
            "Your purchase has been processed successfully, and a charge will be made to your credit card in the very near future.",
            "We have finished processing your purchase and will send you a bill as soon as possible.",
            "As a result of your purchase being processed and verified, a fee will be deducted from your account.",
            "Your credit card will be debited after the steps involved in the purchase confirmation have been completed. I am appreciative of the assistance you have provided for my efforts.",
            "We are happy to let you know that your order has been completed, and any applicable discounts have been deducted from the total price.",
            "It gives me great pleasure to inform you that your transaction has been updated to reflect the appropriate pricing adjustments at this time.",
            "I'm happy to inform you that your order has been placed after I've deducted the value of any eligible coupons from the total cost of your purchase.",
            "The amount of your purchase will be deducted from your credit card as soon as it has been validated and approved.",
            "As soon as we have finished processing your transaction, we will deduct the money from your account as quickly as possible.",
            "You have successfully placed an order, and a charge will be made to your credit card in the very near future.",
            "Following the verification of the purchase, the transaction will be processed, at which point a charge will appear on your card.",
            "We will initiate the transaction to your credit card as soon as your order has been validated and processed.",
            "After the completion of the verification process, a charge will be made to your credit card.",
            "As a result of the order processing going through without a hitch, it has been established that the appropriate amount has been taken from your credit card.",
            "It gives us great pleasure to inform you that your transaction was completed successfully after you used any discounts that were applicable to your order.",
            "It gives me great pleasure to inform you that your purchase has been sent in successfully after any and all discounts that were available have been applied.",
            "It gives me great pleasure to inform you that the transaction you submitted was successfully completed, and the appropriate discounts were applied.",
            "Your order has been processed properly, and there will be a charge applied to your account in the very near future to pay the cost of the item (or items) that you purchased.",
            "When your order was successfully placed, the whole cost that incurred as a result of doing so will be deducted from your available balance and sent to your account.",
            "The transaction that you requested has been approved, and there will be a charge applied to your account in the very near future.",
            "Your request to buy has been granted approval, and the money will be deducted from your account in the not too distant future.",
            "Your purchase has been processed without a hitch, and you may anticipate a charge being put through on your account in the very near future.",
            "Following the completion of a smooth and fruitful transaction about the confirmation of your purchase, a charge has been made to your account. We are grateful for the help you have provided.",
            "I am pleased to inform you that your transaction was successfully processed, and any applicable discounts have been deducted from your total.",
            "Your order has been properly processed, and I am happy to inform you that the total value of your purchase has been successfully subtracted from any and all applicable discounts.",
            "Following the completion of the order verification process, a charge will be made to your account.",
            "Your purchase has been processed without a hitch, and the necessary funds will be taken out of your account at some point in the not-too-distant future.",
            "Your order has been processed successfully, and the fee that was associated with it has been deducted from the account that you provided.",
            "Your credit card will be debited the whole amount of the purchase as soon as it is established that the transaction really took place.",
            "Your account will be charged in a short period of time after the confirmation of your transaction, which has just taken place.",
            "Following the verification that your purchase was made in good faith, a transaction fee will be added to the balance of your credit card or PayPal account.",
            "A transaction has been completed and a charge has been issued to your account as a result of the successful processing of your order confirmation. I am thankful for the consistent assistance you provide.",
            "We are ecstatic to inform you that your transaction has been successfully finalized after the use of all discounts you were qualified for.",
            "After adding any and all discounts that were relevant to your purchase, it is my pleasure to inform you that your order has been successfully submitted.",
            "Even after taking into account all available discounts, it is my pleasure to inform you that your order has been successfully placed.",
            "After the processing of your transaction has been completed, an immediate charge will be made to the card that you provided.",
            "We have successfully accepted your order, and the corresponding payment will be taken out of your account at once.",
            "We have acknowledged receipt of your order and will get started on the processing of the transaction to your credit card right away.",
            "Your transaction was completed successfully, and a charge will be made on your card in the very near future.",
            "Your transaction went through without a hitch, and we will send the bill to you as soon as we can.",
            "Your transaction will be processed and authorized, which will result in a charge being added to your account when it has been completed.",
            "Your credit card will be charged as soon as the required steps to confirm the transaction have been completed, after which the money will be immediately deducted. I am quite grateful to you for the aid that you have provided to me in regard to my efforts.",
            "We are pleased to inform you that your order has been successfully placed, and any discounts that were relevant to your purchase have been applied to your transaction.",
            "It gives me great pleasure to notify you that your order has been sent in, and any discounts on prices that were available to it have already been applied.",
            "It gives me great pleasure to notify you that your order has been submitted and that it will be processed as soon as the relevant discounts have been subtracted from the overall cost of your transaction.",
            "The whole amount of the purchase will be taken from your bank account as soon as the validity of your credit card is verified and the transaction is given the go-ahead to proceed.",
            "The amount that you are responsible for will be withdrawn from your account as soon as we have finished processing your transaction in its entirety.",
            "You have successfully finished an order, and the corresponding payment will be taken from your credit card in a little while.",
            "Following verification that the purchase was made legally, the transaction will be finalized, at which point your credit card will be charged.",
            "We shall initiate the processing of a payment to your credit card as soon as it has been verified whether or not your purchase was conducted within the law.",
            "After your transaction has been successfully processed, the corresponding amount will be deducted from your credit card.",
            "It has been established that a charge of some kind has been made against the credit card that you provided as a consequence of the successful completion of your transaction. This conclusion was reached as a result of the fact that your transaction was successfully completed.",
            "It is with great pleasure that we notify you that your purchase was processed without a hitch after you applied any discounts that were relevant.",
            "I am happy to notify you that your purchase has been received, and any discounts that were eligible for it have been applied. I am looking forward to hearing from you in the near future.",
            "I am ecstatic to share with you the wonderful news that the savings that were available to your transaction have been successfully applied.",
            "Your order has been successfully placed, and the funds will be deducted from your account in a little while.",
            "Your order has been successfully submitted, and a deduction will be made from your account in the next short while to cover the cost of the item(s) you ordered.",
            "Your order has been successfully placed, and there will be a charge made to your account for the amount that was incurred as a result.",
            "Your purchase has been validated, and there will be a charge applied to your account in the very near future.",
            "Your purchase has been validated, and a charge will be made to your account in the very near future. We are grateful for the support you have given to our company.",
            "Your purchase has been successfully processed, and there will be a charge made to your account in the near future.",
            "After the completion of the successful processing of your purchase confirmation, a charge has been made to your account. Your patronage is much appreciated.",
            "I am happy to let you know that your purchase has been placed once all of the discounts have been applied.",
            "I am pleased to inform you that your transaction was completed successfully with all of the applicable discounts being deducted.",
            "After deducting all of the applicable discounts from your order total, I am pleased to inform you that it has been submitted successfully. After the verification of your order, a charge will be sent to your account.",
            "Your order has been processed successfully, and there will be a withdrawal of funds from your account in the very near future.",
            "Your order has been successfully placed, and the fee that was associated with it will be deducted from your account. After the verification of your order, a charge will be processed to your account in a short while.",
            "As soon as the legitimacy of your purchase has been established, a charge will promptly appear on your account.",
            "After the validity of your purchase has been established, a transaction fee will be applied to your credit card or PayPal account.",
            "A transaction has been processed and a charge has been made to your account as a result of the successful processing of your purchase confirmation. I am grateful for your continued support.",
            "We are pleased to inform you that your order was processed after any and all discounts were applied.",
            "After taking into account all of the available discounts, I am pleased to inform you that your order has been submitted successfully.",
            "It gives me great pleasure to inform you that your order has been successfully placed, even after taking into account all of the available discounts.",
            "The processing of your purchase will immediately result in a charge being made to the card you provided.",
            "Your order has been received, and the corresponding payments will be deducted from your account in the next instant.",
            "We have received your order and will begin processing the charge to your card at the earliest opportunity.",
            "We were able to complete the processing of your transaction, and a charge will be applied to your card in the very near future.",
            "Your order has been done without a hitch, and we will send the bill to you as soon as we can.",
            "As a consequence of your purchase being processed and accepted, there will be a charge made to your account.",
            "Your credit card will be deducted the amount immediately after the conclusion of the steps required to confirm the transaction. I am really grateful for the help you have provided for my efforts.",
            "We are pleased to inform you that your order has been placed, and any discounts that were eligible have been applied to your purchase.",
            "It gives me great pleasure to notify you that your purchase has been sent in with the appropriate price reductions already applied.",
            "It is my pleasure to notify you that your purchase has been sent, and will be processed as soon as the relevant coupons have been subtracted from the total amount of your transaction.",
            "Your credit card will be debited the whole amount of the purchase as soon as it has been validated and given the go-ahead.",
            "As soon as we finish processing your transaction, the amount of money that you owe will be taken out of your account.",
            "You have done everything correctly to make an order, and the payment for it will be deducted from the card you provided in a short while.",
            "After the validity of the purchase has been established, the transaction will be executed, and a charge will be made to your card.",
            "We shall initiate the processing of a payment to your credit card as soon as the legitimacy of your order has been established.",
            "After the successful completion of your purchase, a charge will be sent to your credit card.",
            "It has been established that a charge of some kind has been made against the credit card that you provided as a consequence of the successful completion of your transaction. We are grateful for your support of our company.",
            "We are happy to notify you that your purchase was processed successfully after you applied any discounts that were relevant to it.",
            "I am pleased to notify you that your purchase has been sent in after all of the discounts have been applied to it, and I look forward to hearing from you soon.",
            "I am pleased to notify you that the discounts that applied to your transaction were successfully applied when it was processed.",
            "Your order has been submitted successfully, and the money will be taken out of your account in a short time to cover the cost of the item(s) you ordered.",
            "Your order has been sent in with success, and there will be a charge made to your account in the not too distant future to cover the price of the item (or items) that you have bought.",
            "Your order has been submitted successfully, and a transaction will take place on your payment method to cover the costs that were incurred as a direct consequence of this action.",
            "Your purchase has been verified, and a transaction will be added (within the very near future) to your account for the whole amount that you spent.",
            "Your transaction has been approved, and a fee will be applied to your credit card in the very near future.",
            "The transaction pertaining to your purchase has been completed, and a charge will be applied to your account in the not-too-distant future.",
            "A transaction has been processed and a charge has been applied to your account as a result of the successful completion of the processing of your purchase confirmation. Your continued support is very much appreciated.",
            "It gives me great pleasure to notify you that your transaction was processed without any problems and that all of the discounts that were valid were reduced from the total.",
            "Following the application of any discounts that are eligible to be applied to your purchase, It is my pleasure to notify you that your submission was received and processed successfully.",
            "Following the completion of the order verification process, a charge will be applied to your account.",
            "Your order was successfully completed, and there will be a deduction of monies from your account in the very near future.",
            "Your order has been successfully made, and the cost that was connected with it will be taken from the balance that you have available in your account.",
            "A charge will automatically be applied to your account as soon as it has been determined that your transaction was legitimate and completed successfully.",
            "Following the validation of your order, a transaction will shortly be conducted that will result in a charge being applied to your account.",
            "Following the verification that your purchase was completed successfully, a transaction fee will be charged to either your credit card or your PayPal account, depending on which one you used.",
            "As a consequence of the successful processing of your purchase confirmation, a transaction has been carried out and a charge has been applied to your account. I am appreciative of the ongoing help you provide.",
            "We are happy to notify you that your purchase has been completed, and any and all discounts that apply to it have been taken into account.",
            "I am glad to notify you that your purchase has been successfully submitted, and that this comes after taking into consideration all of the savings that are now available.",
            "It is with great pleasure that I write to let you know that your purchase has been successfully placed, despite the fact that all of the discounts that were available have been applied to it.",
            "During the processing of your transaction, an instant charge will be applied to the card that you supplied.",
            "Your order has been received, and the payments that are associated with it will be taken out of your account in the next moment.",
            "We have acknowledged receipt of your order and will initiate the procedure necessary to bill the purchase to your credit card at the earliest available opportunity.",
            "Your purchase was successfully processed, and a charge will be made to your card in the very near future. We were successful in completing the processing of your transaction.",
            "Your purchase was processed without a hitch, and we will get the bill sent to you as soon as we are able to do so.",
            "Your transaction will result in a charge being applied to your account as a direct result of the processing and acceptance of your purchase.",
            "After completing all of the procedures necessary to validate the transaction, the payment will be taken from your credit card instantly. I want to express my appreciation to you for the assistance that you have offered for my work.",
            "We are happy to let you know that your order has been placed, and any discounts that were applicable to your purchase have been applied.",
            "It is with great pleasure that I write to inform you that your order has been processed, and the proper price reductions have already been applied to your order.",
            "It gives me great pleasure to inform you that your order has been delivered, and that it will be completed as soon as the applicable coupons have been deducted from the total cost of your transaction. I hope this information is helpful.",
            "As soon as the transaction has been verified and approved, the whole value of the purchase will be deducted from the credit card that you used to pay for it.",
            "The sum of money that you are responsible for will be deducted from your account as soon as we have finished processing your transaction in its entirety.",
            "You have completed the order-placing process in every respect successfully, and the funds necessary to pay for it will be taken from the credit card that you gave us in a little time.",
            "The transaction will be carried out, and a charge will be made to your card, when it has been determined whether or not the purchase may be considered legitimate.",
            "As soon as it has been determined that your purchase is legitimate, we will begin the process of making a payment to your credit card using the information that you provided.",
            "A charge will be applied to your credit card after the transaction for your purchase has been successfully completed. We are appreciative of your continued support of our business.",
            "It has been determined that a charge of some type was made against the credit card that you gave as a result of the successful completion of your transaction. This charge was made against the credit card that you provided. We are appreciative of your continued support of our business.",
            "We are pleased to inform you that your transaction was successfully completed after you applied any discounts that were applicable to it. We thank you for your business.",
            "I am delighted to inform you that your order has been processed after any and all discounts have been given to it, and I eagerly anticipate hearing from you in the near future. Thank you for your business.",
            "It gives me great pleasure to inform you that the discounts that were relevant to your purchase were successfully applied when the transaction was executed."
        ]

        msg1 = [
            "To request a refund, contact our customer support team within 7 days of purchase with a detailed explanation of the technical issue and any relevant documentation",
            "The invoice is governed by the laws of the country of our company and any disputes will be resolved under the jurisdiction of that country",
            "Any invoice that is the result of a mistake or error by our company will be corrected and re-issued at no additional cost to the customer",
            "Any unauthorized use of your account or violation of these terms and conditions will result in the termination of your account",
            "Any discounts or promotions offered by our company must be applied at the time of invoice and cannot be applied retroactively",
            "Refunds will only be issued in the case of technical issues that prevent the use of the service, and only at our discretion",
            "If you cancel the service before the end of the subscription period, no refund will be issued for the remaining period",
            "The invoice is considered accepted if payment is received or if no disputes are raised within the specified timeframe",
            "Our digital services are provided 'as is' and we do not guarantee that they will meet your needs or expectations.",
            "Our invoices may be subject to taxes, fees, and other charges, which will be clearly stated on the invoice",
            "All the content in the digital service is the property of the company and protected by copyright laws",
            "Any modifications to the scope of services or timeline must be agreed upon in writing by both parties",
            "By purchasing and using our digital services, you agree to be bound by these terms and conditions",
            "By accepting the goods or services provided, you agree to be bound by these terms and conditions",
            "Refunds will only be issued in the case of technical issues that prevent the use of the service",
            "Any disputes regarding the invoice must be raised in writing within 7 days of the invoice date",
            "All services will be provided in accordance with the agreed upon timeline and scope of work",
            "Refunds will be considered on a case-by-case basis and are at the discretion of the company",
            "Payment for the invoice must be made in full within the timeframe specified on the invoice",
            "No refunds will be issued for digital services that have been fully accessed or used",
            "Payment for our digital services must be made in full before the service is provided",
            "If payment is not received within the specified timeframe, late fees may be applied",
            "Refunds will be issued to the original payment method used at the time of purchase",
            "In case of late payment, legal proceedings may be initiated to recover the debt",
            "By purchasing and using our digital services, you agree to our refund policy",
            "Any invoice disputes must be submitted in writing, with supporting evidence",
            "Our invoices are issued for goods or services provided by our company",
            "No refunds will be issued for subscriptions that have been renewed",
            "Our invoices are payable in the currency specified on the invoice",
            "Our invoices are considered valid and legally binding documents"
        ]

        msg2 = [
            "The customer is responsible for any applicable licenses or other permissions necessary for the delivery of services.",
            "The customer is responsible for any applicable taxes or fees associated with the sale of services or products.",
            "The customer is responsible for any costs associated with the termination of services.",
            "The customer is responsible for any data breaches or security incidents that occur as a result of its use of services.",
            "The customer is solely responsible for all applicable taxes and fees associated with the sale of services.",
            "The customer is solely responsible for all customer information and data provided to the provider.",
            "The customer is solely responsible for any backups of its data and digital assets.",
            "The customer is solely responsible for any claims, losses, damages, or expenses arising from any unauthorized use of services.",
            "The customer is solely responsible for any damages or losses resulting from any breach of the terms and conditions.",
            "The customer is solely responsible for any liability arising from its use of services.",
            "The customer is solely responsible for any losses or damages arising from any breach of the terms and conditions.",
            "The customer is solely responsible for any losses or damages arising from any changes to the terms and conditions of services.",
            "The customer is solely responsible for any losses or damages arising from any unauthorized use of services.",
            "The customer is solely responsible for any losses or damages arising from the termination of services.",
            "The customer is solely responsible for any losses or damages resulting from any breaches of the terms and conditions.",
            "The customer is solely responsible for any losses or damages resulting from any misuse of customer information or data.",
            "The customer is solely responsible for any losses or damages resulting from the customer’s use of services.",
            "The customer is solely responsible for obtaining any necessary licenses or other permissions necessary for the delivery of services.",
            "The customer is solely responsible for the accuracy of data and information provided to the provider.",
            "The customer is solely responsible for the security of its data and digital assets.",
            "The customer will be provided with access to any necessary digital platforms or services required for the delivery of services.",
            "The customer will be responsible for any costs associated with the termination of services.",
            "The customer will be solely responsible for any losses or damages arising from the customer’s use of services.",
            "The customer will comply with all applicable laws and regulations relating to the use of services.",
            "The customer will indemnify the provider against all claims, losses, damages, and expenses arising from the customer’s use of services.",
            "The customer will indemnify the provider against any losses or damages incurred as a result of its use of services.",
            "The customer will not attempt to gain unauthorized access to any systems or networks associated with services.",
            "The customer will not interfere with or disrupt services in any way.",
            "The customer will not use services for any illegal or unethical purposes.",
            "The customer will not use services in any manner that could damage or impair the provider’s systems or networks.",
            "The customer will not use services in any manner that could harm the provider’s reputation or goodwill.",
            "The customer will not use services in any manner that would violate any applicable laws or regulations.",
            "The customer will not use services in any manner that would violate the privacy rights of any third party.",
            "The customer will not use services in any way that competes with the provider’s existing or future services.",
            "The customer will not use services to infringe upon the intellectual property rights of any third party.",
            "The customer will not use services to transmit any customer information or data that is confidential or proprietary.",
            "The customer will not use services to transmit any customer information or data that is false or misleading.",
            "The customer will not use services to transmit any customer information or data that is illegal or prohibited by law.",
            "The customer will not use services to transmit any customer information or data that is in violation of any applicable laws or regulations.",
            "The customer will not use services to transmit any customer information or data that is in violation of any terms and conditions.",
            "The customer will not use services to transmit any customer information or data that is sensitive or private.",
            "The customer will not use services to transmit or store any material that is offensive, defamatory, or otherwise inappropriate.",
            "The customer will not use services to transmit viruses or other malicious code.",
            "The customer will provide clear instructions and feedback in a timely manner.",
            "You are responsible for ensuring that your computer or device meets the necessary technical requirements for using our digital services.",
            "You are responsible for keeping your account information and password secure and confidential.",
        ]

        msg3 = [
            "If you're not satisfied with our services, please contact us within 24 hours and our support team will assist you.",
            "The transaction may take some time to appear on your account statement, but we'll do our best to make sure you receive the best service possible.",
            "Save this email as proof of purchase and refer to our website for instructions on how to download or activate your product.",
            "If you're unhappy with our service, please let us know within 24 hours so we can help you.",
            "The transaction may take a few hours to reflect on your account statement, but we'll work to ensure the best service for you.",
            "Keep this email as proof of purchase and visit our website for instructions on how to download or activate your product.",
            "If you're not satisfied with our services, please reach out to us within 24 hours and our support team will assist you.",
            "The transaction may take some time to show up on your account statement, but we'll do our best to ensure a smooth experience.",
            "Keep this email as proof of purchase and check out our website for instructions on how to download or activate your product.",
            "If you're not happy with our service, please contact us within 24 hours and we'll do our best to assist you.",
            "The transaction may take a while to appear on your account statement, but we'll work to ensure you receive the best service.",
            "If you're not satisfied with our services, please let us know within 24 hours and our support team will help you.",
            "The transaction may take some time to appear on your account statement, but we'll do our best to make sure you receive the best service.",
            "If you're not happy with our service, please call us within 24 hours and our support team will be more than happy to help you.",
            "The transaction may take a few hours to appear on your account statement, but we'll work to ensure the best service for you.",
            "If you're not happy with our service, please let us know within 24 hours and we'll do our best to assist you.",
            "If you're not satisfied with our services, please call us within 24 hours and our support team will help you.",
            "If you're unhappy with our service, please contact us within 24 hours and we'll do our best to resolve any issues.",
            "If you're not happy with our services, please let us know within 24 hours and our support team will assist you.",
            "If you're not satisfied with our service, please contact us within 24 hours and we'll do our best to help you.",
            "The transaction may take a while to show up on your account statement, but we'll work to ensure you receive the best service.",
            "If you're unhappy with our services, please reach out to us within 24 hours and our support team will assist you.",
            "The transaction may take some time to appear on your account statement, but we'll do our best to ensure a smooth experience.",
            "services, please let us know within 24 hours and our support team will assist you. 2) The transaction may take some time to show up on your account statement, but we'll do our best to ensure a smooth experience.",
            "If you're not happy with our service, please contact us within 24 hours and we'll do our best to resolve any issues.",
            "If you're unhappy with our services, please call us within 24 hours and our support team will help you.",
            "If you're not satisfied with our service, please reach out to us within 24 hours and our support team will assist you.",
            "If you're not happy with our services, please contact us within 24 hours and we'll do our best to help you.",
            "If you're unhappy with our service, please let us know within 24 hours and our support team will assist you.",
            "If you're not happy with our service, please reach out to us within 24 hours and we'll do our best to assist you.",
            "The transaction may take some time to show up on your account statement, but we'll work to ensure a smooth experience.",
            "If you're unhappy with our services, please contact us within 24 hours and our support team will help you.",
            "If you're not satisfied with our service, please let us know within 24 hours and our support team will assist you.",
            "The transaction may take some time to reflect",
        ]

        msg4 = [
            "Our team is dedicated to providing you with the best possible service.",
            "The Digital Services team is professional and experienced, and you can trust them to provide you with the best possible services.",
            "If you need to refund or cancel your services, the Digital Services team will be happy to help you.",
            "The Digital Services team is committed to providing you with the best possible experience.",
            "The Digital Services team provides professional, high-quality services that are tailored to your needs.",
            "We are here to help you in case of any issues or concerns you may have.",
            "We strive to provide the best possible service to our clients.",
            "Our team is dedicated to providing excellent customer service.",
            "We value our clients and appreciate their business.",
            "The Digital Services team provides professional, high-quality services that are tailored to your needs.",
            "We are here to help you in case of any issues or concerns you may have.",
            "We want to ensure that you are completely satisfied with our services.",
            "Our team is dedicated to providing you with the best possible experience.",
            "The Digital Services team provides professional, high-quality services that are worth your investment.",
            "We are here to help you in case of any issues or concerns you may have with the services.",
            "We want to ensure you are satisfied with the services we provide, and are happy to offer refunds or cancellations if needed.",
            "We are dedicated to providing excellent customer service and ensuring you are happy with your purchase.",
            "The Digital Services team provides professional, high-quality services that are worth your investment.",
            "We are committed to providing excellent customer service and support, and we are here to help you in case of any issues or concerns.",
            "We strive to provide the best possible service and value to our customers.",
            "We are confident in the quality of our services and stand behind them 100%.",
            "We appreciate your business and thank you for choosing Digital Services.",
            "The Digital Services team is professional and experienced, and can provide you with the best possible services.",
            "We offer a refund or cancellation policy in case you are not satisfied with our services.",
            "We are here to help you in case you have any questions or concerns.",
            "The Digital Services team is professional and experienced, and will provide you with the best possible service.",
            "If you need to refund or cancel your services, the Digital Services team will be happy to help.",
            "The Digital Services team is committed to providing you with the best possible experience.",
            "The Digital Services team is highly professional and experienced. We guarantee you will be satisfied with the services we provide.",
            "If you are not satisfied with the services, we are happy to offer a refund or help you cancel the service.",
            "We are here to help you in any way we can. Please don't hesitate to reach out to us if you have any questions or concerns."
        ]

        msg5 = [
            "To request a refund, contact our customer support team within 7 days of purchase with a detailed explanation of the technical issue and any relevant documentation",
            "The invoice is governed by the laws of the country of our company and any disputes will be resolved under the jurisdiction of that country",
            "Any invoice that is the result of a mistake or error by our company will be corrected and re-issued at no additional cost to the customer",
            "Any unauthorized use of your account or violation of these terms and conditions will result in the termination of your account",
            "Any discounts or promotions offered by our company must be applied at the time of invoice and cannot be applied retroactively",
            "Refunds will only be issued in the case of technical issues that prevent the use of the service, and only at our discretion",
            "If you cancel the service before the end of the subscription period, no refund will be issued for the remaining period",
            "The invoice is considered accepted if payment is received or if no disputes are raised within the specified timeframe",
            "Our digital services are provided 'as is' and we do not guarantee that they will meet your needs or expectations.",
            "Our invoices may be subject to taxes, fees, and other charges, which will be clearly stated on the invoice",
            "All the content in the digital service is the property of the company and protected by copyright laws",
            "Any modifications to the scope of services or timeline must be agreed upon in writing by both parties",
            "By purchasing and using our digital services, you agree to be bound by these terms and conditions",
            "By accepting the goods or services provided, you agree to be bound by these terms and conditions",
            "Refunds will only be issued in the case of technical issues that prevent the use of the service",
            "Any disputes regarding the invoice must be raised in writing within 7 days of the invoice date",
            "All services will be provided in accordance with the agreed upon timeline and scope of work",
            "Refunds will be considered on a case-by-case basis and are at the discretion of the company",
            "Payment for the invoice must be made in full within the timeframe specified on the invoice",
            "No refunds will be issued for digital services that have been fully accessed or used",
            "Payment for our digital services must be made in full before the service is provided",
            "If payment is not received within the specified timeframe, late fees may be applied",
            "Refunds will be issued to the original payment method used at the time of purchase",
            "In case of late payment, legal proceedings may be initiated to recover the debt",
            "By purchasing and using our digital services, you agree to our refund policy",
            "Any invoice disputes must be submitted in writing, with supporting evidence",
            "Our invoices are issued for goods or services provided by our company",
            "No refunds will be issued for subscriptions that have been renewed",
            "Our invoices are payable in the currency specified on the invoice",
            "Our invoices are considered valid and legally binding documents",
        ]

        cust_msg2 = [
            "To confirm or cancel this order please call us at " + tfn + "",
            "To confirm or deny this renewal please call us at " + tfn + "",
            "To accept or cancel this subscription. Call us at " + tfn + "",
            "To confirm or cancel this subscription. Call us at " + tfn + "",
            "To accept or deny this subscription please call us at " + tfn +
            "",
            "To get any further information, please contact us at " + tfn +
            ".",
            "Please call us at " + tfn + " to verify or cancel your renewal.",
            "If you want to accept or cancel this order. Call us at " + tfn +
            "",
            "To contact us at any time, please call " + tfn + ". " + tfn + "",
            "To accept or cancel this subscription please call us at " + tfn +
            "",
            "If you want to confirm or reject this order. Call us at " + tfn +
            "",
            "To confirm or cancel this subscription please call us at " + tfn +
            "",
            "To get in touch with customer service, dial " + tfn +
            " at any time.",
            "Please contact " + tfn +
            " to verify or terminate your membership.",
            "Please contact us at " + tfn +
            " to verify or cancel your purchase.",
            "Please contact us at " + tfn +
            " to confirm or cancel your renewal.",
            "Please contact us at " + tfn +
            " to confirm or cancel this purchase.",
            "To confirm or terminate your membership, please call us at " +
            tfn + ".",
            "For immediate assistance, please call our toll-free number: " +
            tfn + ".",
            "If you want to accept or reject this subscription. Call us at " +
            tfn + "",
            "If you would want to confirm or cancel this order. Call us at " +
            tfn + "",
            "If you need to verify or rescind this purchase. Reach us at " +
            tfn + ".",
            "If you need to get in touch with us immediately, you may dial " +
            tfn + ".",
            "Let us know whether you accept or reject this order. Call us at "
            + tfn + "",
            "Please call us at " + tfn +
            " to find out whether your request is feasible.",
            "Should you have any queries, you may contact us on this number: "
            + tfn + ".",
            "At any moment, you may reach out to the support team by dialing "
            + tfn + ".",
            "Please contact us at " + tfn +
            " to confirm your subscription or cancel it.",
            "Feel free to call us at the following number with any inquiries: "
            + tfn + ".",
            "To verify or terminate this subscription, please call " + tfn +
            " right away.",
            "Please contact us at the number " + tfn +
            " to verify or decline this renewal.",
            "Call us at " + tfn +
            " to make sure we can go through with this transaction.",
            "Please contact us at " + tfn +
            " if you want to confirm or modify this order.",
            "You may contact " + tfn +
            " to confirm or cancel your membership at any time.",
            "If you agree with or disagree with this arrangement. Reach us at "
            + tfn + ".",
            "If you'd like to confirm or cancel this renewal, please call us at "
            + tfn + ".",
            "Please contact us at " + tfn +
            " so that we can confirm or cancel this purchase.",
            "If you would want to accept this order, please do so now. Call us at "
            + tfn + "",
            "Requesting confirmation/cancellation of subscription. Reach us at "
            + tfn + ".",
            "Please call us at " + tfn +
            " so that we may confirm or cancel this transaction.",
            "Please call us at " + tfn +
            " if you want to confirm or cancel this transaction.",
            "to either continue with this subscription or terminate it. Call us at "
            + tfn + "",
            "Please go here to see your order details or cancel it. Reach us at "
            + tfn + ".",
            "Please give us a call at " + tfn +
            " if you want to accept or cancel this purchase.",
            "Get in touch with us at " + tfn +
            " if you have any concerns or queries. " + tfn + "",
            "Please click here to verify or cancel your subscription. Reach us at "
            + tfn + ".",
            "If you choose to proceed with this order or to revoke it. Reach us at "
            + tfn + ".",
            "If you want to confirm or cancel. If you have any questions contact us at "
            + tfn + "",
            "Please contact us at " + tfn +
            " to confirm whether or not we will fulfill this order.",
            "Please contact us at " + tfn +
            " if you would like to confirm or cancel this purchase.",
            "If you choose to accept or decline this transaction, please contact us at "
            + tfn + ".",
            "If you would like to confirm or cancel this transaction, please call us at "
            + tfn + ".",
            "If you need to cancel this order or have any concerns, please call us at "
            + tfn + ".",
            "Calling " + tfn +
            " is the best way to get in touch with us at any time. " + tfn +
            "",
            "If you have any questions, feel free to contact us at the following number: "
            + tfn + ".",
            "If you would want to confirm or reverse this transaction, please call us at "
            + tfn + ".",
            "Please call us at " + tfn +
            " if you have any questions or need any further information.",
            "to either keep up with this subscription or cancel it altogether. Call us at "
            + tfn + "",
            "Please contact us at " + tfn +
            " if you would like to accept or cancel this subscription.",
            "You may call " + tfn +
            " at any time to speak with a customer service representative.",
            "For questions about your subscription or to cancel it, you may reach us at "
            + tfn + ".",
            "Please contact us at " + tfn +
            " if you would like to confirm or cancel this subscription.",
            "If you would like to verify or cancel this order, please click here. Call us at "
            + tfn + "",
            "Get in contact with us at " + tfn +
            " to verify or revoke your consent to this transaction.",
            "To confirm your renewal or to cancel it, please give us a call at the number "
            + tfn + ".",
            "If you want to verify or cancel your order. If you have any questions call us at "
            + tfn + "",
            "If you would like to accept or decline this order, please click here. Call us at "
            + tfn + "",
            "To either validate or terminate this subscription, please click here. Call us at "
            + tfn + "",
            "Please let us know whether you will be carrying out this request. Reach us at "
            + tfn + ".",
            "If you would like to verify or cancel your purchase, please give us a call at "
            + tfn + ".",
            "Please contact our toll-free line at any time if you need emergency assistance: "
            + tfn + ".",
            "Dial " + tfn +
            " if you have any queries or would want to have a talk with us. " +
            tfn + "",
            "Please contact us at " + tfn +
            " if you have any questions or want to cancel this purchase.",
            "Upon request, we will happily confirm or refuse this renewal. Dial "
            + tfn + " to reach us.",
            "If you are willing to comply with our request, please do so right now. Call us at "
            + tfn + "",
            "We ask that you get in touch with us at our toll-free number as soon as possible: "
            + tfn + ".",
            "To get in contact with us, please call our toll-free number, " +
            tfn + ", as soon as possible.",
            "Dial " + tfn +
            " to speak with a representative about confirming or canceling your membership.",
            "Please indicate whether you want to accept or decline this subscription. Call us at "
            + tfn + "",
            "Please comply with this directive immediately if you want to comply. Reach us at "
            + tfn + ".",
            "Calling us at the number " + tfn +
            " is the best way to confirm or terminate your membership.",
            "Please let us know whether you will be accepting or declining this order. Call us at "
            + tfn + "",
            "If you would like to confirm or cancel this subscription, please call our office at "
            + tfn + ".",
            "If you accept or refuse this subscription, please phone us at the following number: "
            + tfn + ".",
            "Whether you want to confirm or cancel. To ask inquiries or make an appointment, dial "
            + tfn + ".",
            "If you would like to confirm or cancel your subscription, please give us a call at "
            + tfn + ".",
            "We'll be happy to confirm or reject this renewal. Our customer service is available at "
            + tfn + "",
            "We'll gladly confirm or decline this renewal upon request. To contact us, please dial "
            + tfn + ".",
            "If you need to check on your order or cancel it. Call us at " +
            tfn + " if you have any questions.",
            "If you plan to comply with this request, please let us know. For assistance, dial "
            + tfn + ".",
            "Get in touch with us at " + tfn +
            " when you've made up your mind about accepting this membership.",
            "If you want to accept or decline this order, just click here. You may contact us at "
            + tfn + ".",
            "The option to resume or discontinue receiving this newsletter. You may contact us at "
            + tfn + ".",
            "If you wish to confirm or make changes to this order, please get in touch with us at "
            + tfn + ".",
            "To confirm or cancel this renewal, kindly get in touch with us at the following number: "
            + tfn + ".",
            "Dial this number at any time if you feel the need to get in contact with us right away: "
            + tfn + ".",
            "Please don't hesitate to get in touch with us at this number if you have any questions: "
            + tfn + ".",
            "Please give us a call at the following number to either confirm or cancel this renewal: "
            + tfn + ".",
            "Please give us a call at the number " + tfn +
            " so that we can verify or terminate this transaction.",
            "When you've decided whether or not to accept this subscription, please give us a call at "
            + tfn + ".",
            "If you want to check the details of this purchase or cancel it. We may be reached at "
            + tfn + ".",
            "If you have any questions, please don't hesitate to get in touch with us at this number: "
            + tfn + ".",
            "Please give the number " + tfn +
            " a call as soon as possible to confirm or cancel this subscription.",
            "The decision to continue receiving this newsletter or to stop receiving it. Reach us at "
            + tfn + ".",
            "If you would like to verify that we are able to complete this purchase, please call us at "
            + tfn + ".",
            "Is it a confirmation or a cancellation? Call " + tfn +
            " for assistance or to schedule an appointment.",
            "If you would like to confirm, change, or cancel this purchase, please give us a call at "
            + tfn + ".",
            "You may get in touch with the customer service staff at any time by contacting the number "
            + tfn + ".",
            "Please give us a call at the following number to either confirm or cancel your membership: "
            + tfn + ".",
            "Give us a call at the number " + tfn +
            " to verify that we will be able to complete this transaction.",
            "Your response will determine whether or not we proceed with this subscription. Reach us at "
            + tfn + ".",
            "In order to determine whether or not your request may be fulfilled, please give us a call at "
            + tfn + ".",
            "Please contact us at " + tfn +
            " to confirm whether you would want to accept or decline this subscription.",
            "We need to know right away whether you're going to accept or reject this order. Reach us at "
            + tfn + ".",
            "If you wish to follow this instruction, you should do it immediately. You may contact us at "
            + tfn + ".",
            "Please click here to confirm that you will be accepting or rejecting this order. Reach us at "
            + tfn + ".",
            "Please contact us at the below number if you want to accept this subscription or to cancel it. "
            + tfn + ".",
            "If you need to check on your order or cancel it. Call us at " +
            tfn + " if you have any further inquiries.",
            "If you wish to confirm or cancel this transaction, please give us a call at the following number: "
            + tfn + ".",
            "Please click here to see the specifics of your purchase or to cancel it. We may be reached at "
            + tfn + ".",
            "If you're interested in accepting or declining this subscription, please choose one. Reach us at "
            + tfn + ".",
            "Please click on this link if you want to check the status of this order or to cancel it. Call us at "
            + tfn + "",
            "Please click on this link if you would like to either confirm or cancel your membership. Call us at "
            + tfn + "",
            "If you would want to accept or decline this transaction, please contact us at the following number: "
            + tfn + ".",
            "If you want to accept this subscription or to cancel it, please contact us at the following number. "
            + tfn + ".",
            "If you agree or disagree with the current arrangement, please explain why. We may be reached at "
            + tfn + ".",
            "Please contact us at " + tfn +
            " if you need to cancel this purchase or if you have any questions or concerns.",
            "If you intend to abide by this request, please let us know as soon as possible. For help, phone "
            + tfn + ".",
            "You may confirm or cancel your membership at any moment by calling "
            + tfn + ". The number is always available.",
            "I would like to request confirmation of, or cancellation of, my membership. We may be reached at "
            + tfn + ".",
            "Depending on your preference, we will gladly accept or deny this renewal. Our customer service line is: "
            + tfn + "",
            "Please call us at the following number to let us know whether you accept or decline this subscription: "
            + tfn + ".",
            "If you have any questions or issues, please get in contact with us at the following number: "
            + tfn + ". " + tfn + "",
            "If you would like to confirm or terminate your membership, please click here. We may be reached at "
            + tfn + ".",
            "If you would like to verify or cancel this transaction, please give us a call at the following number: "
            + tfn + ".",
            "We ask that you get in touch with us at this number " + tfn +
            " so that we can verify or terminate this transaction.",
            "If you have any questions or would like to speak with a member of our staff, please call "
            + tfn + ". " + tfn + "",
            "Please let us know if you would like to accept this subscription by calling us at the following number: "
            + tfn + ".",
            "If you would want to double check your permission for this transaction or withdraw it, please call us at "
            + tfn + ".",
            "Please click this link if you would want to acknowledge receipt of this purchase or cancel it. Call us at "
            + tfn + "",
            "whether you decide to go forward with this order, or if you decide to cancel it. We may be reached at "
            + tfn + ".",
            "Please give us a call at the number " + tfn +
            " if you have any questions about this transaction or want to cancel it.",
            "Please get in touch with us at " + tfn +
            " regardless of whether you decide to go through with this transaction or not.",
            "You may either confirm or remove your permission to this transaction by calling us at the following number: "
            + tfn + ".",
            "Please don't hesitate to get in touch with us at the following number if you have any inquiries or concerns: "
            + tfn + ".",
            "Upon receiving your request, we will happily either confirm or refuse this renewal. To reach us, please ring "
            + tfn + ".",
            "We are pleased to either accept or decline this renewal at your request. Our customer support is accessible at "
            + tfn + "",
            "If you would like to confirm or cancel this transaction, please get in touch with us at the following number: "
            + tfn + ".",
            "If you have any problems or would want to cancel this order, please give us a call at the following number: "
            + tfn + ".",
            "Kindly indicate whether you would like to accept or refuse this subscription in the space provided. Call us at "
            + tfn + "",
            "If you would like to confirm or cancel this subscription, please get in touch with us at the following number: "
            + tfn + ".",
            "If you want to check the status of your purchase or cancel it, please call. Call us at "
            + tfn + " if you have any queries.",
            "To talk with a professional regarding verifying or canceling your membership, please call the following number: "
            + tfn + ".",
            "You may reach our office at " + tfn +
            " if you have any questions about this subscription or if you would want to cancel it.",
            "Please call us at the following number, " + tfn +
            ", to let us know whether you want to accept or decline this subscription.",
            "If you would want to accept this subscription or cancel it, please get in touch with us at the following number: "
            + tfn + ".",
            "We would appreciate it if you could get in contact with us as soon as possible at our toll-free number, which is "
            + tfn + ".",
            "If you wish to be compliant, you should comply with this guideline as soon as possible. We may be reached at "
            + tfn + ".",
            "We would appreciate it if you could let us know whether or not you will be able to fulfill this order. Call us at "
            + tfn + "",
            "Please call us at the following number (" + tfn +
            ") if you have any questions about this renewal or if you want to cancel it.",
            "Kindly let us know if you intend to carry out this request by responding to this message. We may be reached at "
            + tfn + ".",
            "Simply click here to accept or cancel this order, depending on your preference. You may reach us at this number: "
            + tfn + ".",
            "You may contact us if you need to verify or cancel your purchase. If you have any questions, please contact us at "
            + tfn + ".",
            "In response to your inquiry, we will gladly either confirm or decline this renewal. You may contact us by calling "
            + tfn + ".",
            "If you want to verify or cancel your order. In the event that you have any inquiries, please get in touch with us at "
            + tfn + ".",
            "Please give us a call at the following number: " + tfn +
            " as soon as you have chosen whether or not to accept this subscription.",
            "If you would like to speak with a member of our staff, please call our toll-free number as soon as possible, which is "
            + tfn + ".",
            "You are strongly encouraged to act promptly in order to comply with this directive. You may reach us at this number: "
            + tfn + ".",
            "To confirm whether you want to accept or refuse this subscription, please get in touch with us at the following number: "
            + tfn + ".",
            "You may contact us if you need to verify or cancel your purchase. If you have any more questions, please contact us at "
            + tfn + ".",
            "When you have made up your mind about accepting this membership, please call us at the following number: "
            + tfn + " and let us know.",
            "The choice to either continue getting this newsletter or end your subscription to it. You may reach us at this number: "
            + tfn + ".",
            "The choice between carrying on with the delivery of this newsletter or terminating the service. We may be reached at "
            + tfn + ".",
            "If you want to confirm your reservation or cancel it. Dial " +
            tfn +
            " to get answers to your questions or to schedule an appointment.",
            "If you would like to check that we are able to carry out this transaction, please give us a call at the following number: "
            + tfn + ".",
            "We're waiting for your feedback before deciding whether or not to continue with this subscription. You may contact us at "
            + tfn + ".",
            "Depending on how you respond, we will decide whether or not to go forward with this subscription. We may be reached at "
            + tfn + ".",
            "Please call us at the following number if you have any questions about this transaction or if you would want to cancel it. "
            + tfn + ".",
            "If you would want to accept this subscription or if you would like to cancel it, please contact us at the phone shown below. "
            + tfn + ".",
            "We need an immediate response informing us of your intention to either accept or decline this order. We may be reached at "
            + tfn + ".",
            "Please call us at the following number, " + tfn +
            ", whether you would like to accept this subscription or if you would want to cancel it.",
            "Please call us at the following number, " + tfn +
            ", so that we can confirm whether you would want to accept or decline this subscription.",
            "Please call this number if you have any questions or would want to confirm if you would like to proceed with this transaction. "
            + tfn + ".",
            "Please call us at the following number if you want to either accept this subscription or cancel it if you have already done so. "
            + tfn + ".",
            "If you want to check the status of your order or cancel it. If you have any questions, please contact us at the following number: "
            + tfn + "",
            "Please pick between agreeing to this subscription and refusing it if you have any interest in doing so. We may be reached at "
            + tfn + ".",
            "We ask that you get in touch with us at this number " + tfn +
            " so that we can confirm whether or not we will be able to complete this request.",
            "Please confirm that you will be accepting or declining this order by clicking on the link provided below. We may be reached at "
            + tfn + ".",
            "We are pleased to either accept or decline this renewal at your request. You may reach our customer support department at this number: "
            + tfn + "",
            "We need you to call us at this number " + tfn +
            " so that we can verify or cancel this transaction. Thank you for your cooperation in this matter.",
            "We are happy to either approve or reject this renewal, depending on your choice. Here is the number to call if you have any questions: "
            + tfn + ".",
            "Is this a confirmation, or do we need to make further arrangements? Dial this number ("
            + tfn + ") if you need help or want to make an appointment.",
            "We are happy to either approve or reject this renewal, depending on your choice. To reach our friendly customer support team, please call "
            + tfn + ".",
            "Please give us a call at the following number: " + tfn +
            ", if you would like to verify that you have given consent for this transaction or revoke it.",
            "As soon as possible, please let us know whether you will be fulfilling this order, or if you will be rejecting it. You may contact us at "
            + tfn + ".",
            "Please call us at the following number, " + tfn +
            ", if you have any questions about the status of this subscription or if you would want to cancel it.",
            "At your discretion, we will either accept or deny this renewal. Thank you for your business. Our customer service may be reached at this number: "
            + tfn + "",
            "If you want to accept or decline this order, just click here. Calling "
            + tfn +
            " will confirm or cancel your membership. You may contact us at " +
            tfn + ".",
            "Please get in touch with us at the following number, " + tfn +
            ", if you would like to confirm whether or not you would want to proceed with this transaction.",
            "Depending on your preference, we will gladly accept or deny this renewal. Get in touch with us at "
            + tfn + " to speak with our helpful customer service staff.",
            "If you have any inquiries or would want to confirm whether or not you would like to go forward with this transaction, please phone the above number. "
            + tfn + ".",
            "Please call the number shown above if you have any questions or would want to confirm whether or not you would like to proceed with this transaction. "
            + tfn + ".",
            "Whatever you decide on this renewal, we will respect your wishes. We really value your business. If you need to reach our customer service, please dial "
            + tfn + ".",
            "If you want to check the status of your purchase or cancel it, please call. If you have any more questions, please contact us at the following number: "
            + tfn + ".",
            "Before making a final decision on whether or not to continue with this membership, we would want to hear your comments. You may reach us at this number: "
            + tfn + ".",
            "If you have questions about your purchase or want to cancel it, please contact us immediately. Get in touch with us at this number if you have any inquiries: "
            + tfn + "",
            "to either continue with this subscription or terminate it. Please give us a call at the following number to confirm or cancel this order: "
            + tfn + ". Call us at " + tfn + "",
            "If you want to check the status of your order or cancel it. In the case that you have any questions, please do not hesitate to call us at the following number: "
            + tfn + ".",
            "Kindly let us know whether you can complete this request. Please contact us at "
            + tfn +
            " to confirm your acceptance of this order or to cancel it. Reach us at "
            + tfn + ".",
            "If you have any questions about your purchase or want to cancel it, please get in touch with us. In the event that you have any inquiries, you may reach us at "
            + tfn + ".",
            "Please click here to confirm that you will be accepting or rejecting this order. The subscription may be confirmed or canceled by calling "
            + tfn + ". Reach us at " + tfn + ".",
            "If you have any questions or would want to confirm whether or not you would like to continue with this transaction, please phone the number that has been provided. "
            + tfn + ".",
            "If you have any questions about your purchase or want to cancel it, please get in touch with us. In the event that you have any more inquiries, you may reach us at "
            + tfn + ".",
            "If you would like to accept or decline this order, please click here. You may confirm or cancel this subscription by giving us a call at the number "
            + tfn + ". Call us at " + tfn + "",
            "To accommodate your needs, we are happy to either accept or decline this renewal. Please let us know which option you prefer. Our toll-free number for customer care is "
            + tfn + ".",
            "At your discretion, we will either accept or deny this renewal. Thank you for your business. You may call this number to get in touch with our customer service department: "
            + tfn + "",
            "Please let us know whether you will be accepting or declining this order. Please give us a call at "
            + tfn +
            " whether you want to accept this order or cancel it. Call us at "
            + tfn + "",
            "We need to know right away whether you're going to accept or reject this order. If you want to accept this order or cancel it, please contact us at "
            + tfn + ". Reach us at " + tfn + ".",
            "Whatever decision you make on this renewal, we are pleased to either agree with it or disagree with it. If you have any questions, please contact us at the following number: "
            + tfn + ".",
            "We would appreciate it if you could let us know as soon as possible whether you plan to fulfill this order or if you will be rejecting it. You may reach us at this number: "
            + tfn + ".",
            "If you're interested in accepting or declining this subscription, please choose one. To either keep this subscription active or cancel it, please call us at "
            + tfn + ". Reach us at " + tfn + ".",
            "To confirm or reverse this purchase, please click the link provided. You may verify or terminate your membership at any time by calling our toll-free number, "
            + tfn + ". Reach us at " + tfn + ".",
            "We'll take your decision on this renewal under advisement. The patronage you've shown is much appreciated. This is the number to call to get in touch with our customer support department: "
            + tfn + ".",
            "Get back to us and let us know whether you're capable of fulfilling this request. If you would like to cancel or confirm this purchase, please call us at "
            + tfn + ". You may contact us at " + tfn + ".",
            "Whatever decision you make on this renewal, we are pleased to either agree with it or disagree with it. Please dial this number, "
            + tfn +
            ", to speak with a member of our helpful customer service staff.",
            "Simply click here to accept or cancel this order, depending on your preference. You may confirm or cancel your membership by calling the number "
            + tfn + ". You may reach us at this number: " + tfn + ".",
            "For the purpose of determining whether or not we will be able to fulfill this request, we kindly ask that you get in contact with us at this number ("
            + tfn + ") so that we may confirm our ability to do so.",
            "This renewal will either be accepted or declined based on the decision that you make. I am grateful to you for your patronage. You may get in touch with our customer support team at this number: "
            + tfn + ".",
            "We will honor any choice you make about the renewal of this subscription. We place a high emphasis on your patronage. If you need to get in touch with our customer care, please call this number: "
            + tfn + ".",
            "If you wish to check the progress of your order or cancel it, you may do either of those things here. Please do not hesitate to get in touch with us at the following phone if you have any inquiries: "
            + tfn + "",
            "Please get in touch with us as soon as possible if you want clarification on your purchase or wish to have it canceled. If you have any questions, please don't hesitate to call us at the following number: "
            + tfn + "",
            "Please use the link below to either finalize this transaction or cancel it. If you have any questions about your subscription or want to cancel it, please contact our toll-free hotline, "
            + tfn + ". You may contact us at " + tfn + ".",
            "To accommodate your needs, we are happy to either accept or decline this renewal. Please let us know which option you prefer. Dial our number, "
            + tfn +
            ", to talk with a member of our friendly and knowledgeable customer support team.",
            "Please click this link if you would want to acknowledge receipt of this purchase or cancel it. Simply giving us a call at the following number, "
            + tfn +
            ", will allow you to either confirm or cancel this membership. Call us at "
            + tfn + "",
            "As soon as possible, please let us know whether you will be fulfilling this order, or if you will be rejecting it. Please call us at "
            + tfn +
            " to confirm your purchase acceptance or for a cancellation. You may contact us at "
            + tfn + ".",
            "Please confirm that you will be accepting or declining this order by clicking on the link provided below. Calling in to the number "
            + tfn +
            " will allow you to either confirm or cancel your membership. We may be reached at "
            + tfn + ".",
            "We need an immediate response informing us of your intention to either accept or decline this order. Please get in touch with us at this number "
            + tfn +
            " if you wish to either accept this order or cancel it. We may be reached at "
            + tfn + ".",
            "Please let us know if you can fulfill this request as soon as possible. We ask that you get in touch with us at this number "
            + tfn +
            " to either confirm that you will be accepting this purchase or to cancel it. We may be reached at "
            + tfn + ".",
            "Your choice on the renewal of this contract will be carefully considered by our team. We are grateful for the support and business that you have given us. Calling this number will put you in contact with our customer service department: "
            + tfn + ".",
            "We would appreciate it if you could let us know whether or not you will be able to fulfill this order. If you would want to accept this order or if you would like to cancel it, please phone us at the following number: "
            + tfn + ". Call us at " + tfn + "",
            "Please choose your preferred option (acceptance or rejection of this subscription) using the drop-down menu above. If you choose to continue receiving this service or have it canceled, please contact us at "
            + tfn + ". You may contact us at " + tfn + ".",
            "If you're interested in accepting or declining this subscription, please choose one. To either keep this subscription active or cancel it, please call us at "
            + tfn + ". To verify or change this order, please contact us at " +
            tfn + ". Reach us at " + tfn + ".",
            "Please click the link given if you would want to either confirm or cancel this purchase. Simply contacting our toll-free number, "
            + tfn +
            ", at any moment will allow you to check the status of your subscription or cancel it. We may be reached at "
            + tfn + ".",
            "Please pick between agreeing to this subscription and refusing it if you have any interest in doing so. Please contact us at "
            + tfn +
            " if you would want to either maintain the current status of this subscription or terminate it. We may be reached at "
            + tfn + ".",
            "Please get back to us as soon as possible and let us know whether or not you are able to satisfy this requirement. Please give us a call at the number "
            + tfn +
            " if you would like to either cancel or confirm this transaction. You may reach us at this number: "
            + tfn + ".",
            "We would appreciate it if you could let us know as soon as possible whether you plan to fulfill this order or if you will be rejecting it. In order to check that your purchase has been accepted or to cancel it, please give us a call at "
            + tfn + ". You may reach us at this number: " + tfn + ".",
            "In the area provided, please indicate whether you agree or disagree with this subscription. Calling "
            + tfn +
            " will allow you to either keep your subscription active or have it terminated. If you need to reach us immediately, our toll-free number is "
            + tfn + ". You may contact us at " + tfn + ".",
            "If you would want to either complete this transaction or cancel it, please utilize the link that is provided below. Please call our toll-free customer service line at "
            + tfn +
            " if you have any issues regarding your membership or if you would want to cancel it. You may reach us at this number: "
            + tfn + ".",
            "If you would like to either accept that you have received this purchase or cancel it, please click on the link provided. You may either confirm or cancel this subscription by giving us a call at the following number, "
            + tfn +
            ", and following the instructions that will be given to you. Call us at "
            + tfn + "",
            "Please use the space given to indicate whether you agree to or disagree with this subscription. You may continue your membership or have it canceled by calling "
            + tfn + ". Please call our toll-free number, " + tfn +
            ", if you have any questions or want to modify or cancel this order. Reach us at "
            + tfn + ".",
            "We would be grateful if you could let us know whether or not you will be able to complete this order. Please let us know as soon as possible. Please call us at the following number, "
            + tfn +
            ", in order to confirm whether you would want to proceed with this transaction or if you would like to cancel it. Call us at "
            + tfn + "",
            "Please use the drop-down menu shown above to choose the course of action that best suits your needs (acceptance or rejection of this subscription). Please call us at "
            + tfn +
            " if you would want to either continue getting this service or have it terminated if you decide to discontinue it. You may reach us at this number: "
            + tfn + ".",
            "Please choose your preferred option (acceptance or rejection of this subscription) using the drop-down menu above. If you choose to continue receiving this service or have it canceled, please contact us at "
            + tfn + ". Please call us at " + tfn +
            " if you need to check on your purchase or make any adjustments. You may contact us at "
            + tfn + ".",
            "Kindly indicate whether you would like to accept or refuse this subscription in the space provided. You may either go on with this subscription or cancel it by contacting us at the number "
            + tfn +
            ". If you have any questions or would want to cancel or change this purchase, please contact us at the following number: "
            + tfn + ". Call us at " + tfn + "",
            "Please pick between agreeing to this subscription and refusing it if you have any interest in doing so. Please contact us at "
            + tfn +
            " if you would want to either maintain the current status of this subscription or terminate it. Please call us at "
            + tfn +
            " if you need to confirm or make any changes to this order. We may be reached at "
            + tfn + ".",
            "Please get in touch with us right away if you have any inquiries or want to cancel your order. If you have any questions, please contact us at the following number: To keep this subscription going or to cancel it, please call "
            + tfn +
            ". If you need to contact us to change or confirm this order, here is the number to dial: "
            + tfn + ". Reach us at " + tfn + ".",
            "Please indicate whether you agree or disagree with this subscription in the space given and submit your response. You will have the option to either keep your membership current or have it canceled when you call the number "
            + tfn +
            ". To get in touch with us right away, please call our toll-free number, which is "
            + tfn + ". You may reach us at this number: " + tfn + ".",
            "Please make use of the area provided to indicate whether you agree with this subscription or if you do not agree with it. By dialing the number "
            + tfn +
            ", you have the option of maintaining your membership or having it terminated. If you have any issues, or if you would want to change or cancel this purchase, please contact our toll-free number, which is "
            + tfn + ". We may be reached at " + tfn + ".",
            "Please get in touch with us as soon as possible if you want clarification on your purchase or wish to have it canceled. Get in contact with us at this number ("
            + tfn +
            ") if you have any questions about either continuing with this subscription or canceling it: If you have any questions or would want to cancel or change this purchase, please contact us at the following number: "
            + tfn + ". Call us at " + tfn + "",
            "In the box that has been given, I would appreciate it if you could indicate whether you would want to accept or decline this subscription. You are free to continue with this membership or to cancel it at any time by calling our customer service line at "
            + tfn + ". Please call us at the following number, " + tfn +
            ", if you have any questions or if you would want to cancel or make any changes to this transaction. Call us at "
            + tfn + "",
            "Please use the drop-down menu shown above to choose the course of action that best suits your needs (acceptance or rejection of this subscription). Please call us at "
            + tfn +
            " if you would want to either continue getting this service or have it terminated if you decide to discontinue it. If you need to check on the status of your purchase or make any revisions, please give us a call at the following number: "
            + tfn + ". You may reach us at this number: " + tfn + ".",
            "We ask that you get in contact with us as soon as possible if you have any questions or if you would want to cancel your purchase. Please do not hesitate to get in touch with us at the following phone if you have any inquiries: Please contact "
            + tfn +
            " if you would want to continue with this subscription or if you would like to cancel it. If you need to contact us to make changes to this order or confirm it, the number to phone is "
            + tfn + ", which can be found here. We may be reached at " + tfn +
            ".",
        ]

        subheads = [
            "Renewal Invoice", "Auto Renewal", "Thank you for purchase",
            "All Discounts Applied", "Activation Update",
            "Auto-Renewal Invoice", "Thank You for Your Purchase",
            "All Discounts Applicable", "Renew Invoice", "Activation Update",
            "Activation Renewal", "Activation Invoice",
            "Activation Notification", "Auto Invoice"
        ]

        subheads2a = [
            "THIS INVOICE IS ALREADY PAID BY YOU",
            "THIS ORDER IS ALREADY PAID BY YOU",
            "THIS TRANSACTION IS ALREADY PAID BY YOU",
            "THIS TRANSACTION IS ALREADY PAID",
            "THIS INVOICE IS ALREADY PAID",
            "THIS ORDER IS ALREADY PAID",
            "THIS PAYMENT IS ALREADY PAID",
            "THIS TXN IS ALREADY PAID",
            "THIS ORDER IS ALREADY PAID",
            "THIS TXN IS ALREADY MADE",
            "THIS PAYMENT IS ALREADY MADE BY YOU",
            "THIS IS A RENEWAL INVOICE",
            "CHARGE IS ALREADY DEDUCTED",
            "THIS IS A RENEWAL INVOICE",
            "YOU HAVE ALREADY PAID FOR THIS",
            "YOUR CHARGE WILL BE DEDUCTED",
            "YOUR CHARGE IS ALREADY DEDUCTED"
            "YOU HAVE PAID FOR THIS INVOICE ALREADY",
            "TXN WAS SUCCESSFUL FOR PAYMENT",
            "CHARGE WAS SUCCESSFULLY PAID",
            "YOU HAVE ALREADY PAID FOR THIS",
            "Thank you for your payment",
            "Thanks for your payment",
            "Thank you for your purchase",
            "Thanks for your purchase",
            "Thank you for your order",
            "Thanks for your order",
        ]
        subheads2b = [
            "PLEASE DO NOT MAKE ANOTHER PAYMENT",
            "PLEASE DO NOT RE-PAY",
            "PLEASE DO NOT PAY AGAIN",
            "DO NOT MAKE ANOTHER PAYMENT",
            "DO NOT RE-PAY",
            "DO NOT PAY AGAIN"
            "YOU DON'T NEED TO PAY AGAIN",
            "YOU DON'T NEED TO RE-PAY",
            "YOU DON'T NEED TO MAKE ANOTHER PAYMENT",
        ]

        unit_price = [
            '247.47', '248.79', '278.47', '278.79', '288.47', '288.79',
            '278.47', '278.79', '348.47', '348.79', '378.47', '378.79',
            '388.47', '388.79', '378.47', '378.79'
        ]
        unit_price2 = [
            '48.47', '44.79', '78.47', '78.79', '88.47', '88.79', '68.47',
            '68.79'
        ]

        invoice_prefix = [
            'Invoice_', 'Invo ', 'Invoice-', 'PO ', 'PO_', 'Doc_', 'Doc ',
            'Doc-', 'PO-', 'INV', 'INV_', 'INV~', 'INV-', 'Receipt_',
            'Receipt ', 'Receipt-', 'Receipt~', 'Receipt_', 'TXN_', 'TXN ',
            'TXN-', 'TXN~', 'Order_', 'Order ', 'Order-'
        ]

        busname = [
            'Consulting', 'Services', 'Solutions', 'Technologies', 'LLC',
            'Ltd', 'Incorporated', 'Inc', 'Company', 'Co', 'Group',
            'Industries', 'Corporation', 'Corp', 'Corp.', 'Corpo',
            'Foundation', 'Fdn', 'Trust', 'Trustee', 'Trustees', 'Trusts',
            'Institute', 'Institutes', 'Instituto', 'Company', 'PC', 'LLP',
            'Associates', 'Assoc', 'Assoc.', 'Associa', 'Associazione'
        ]

        if tfn != 0:
            for i in range(1, ac):
                download(path1 + "/" + str(i) + ".pdf",
                         selected_invoice_category, str(i), tfn, str(usern))
                # print(str(i) + ".pdf generated")
                # when i is multiple of 10 then print the message
                if i % 10 == 0:
                    print(f"{i}/{ac-1} PDFs generated")
                    time.sleep(2)

            print(f"\n>> {ac-1} PDFs generated for {tfn}")
            # print("attach_file_array=")
            time.sleep(2)
            # file_array = ["1.pdf"]
            # for i in range(2, ac):
            #    file_array.append(str(i) + ".pdf")
            # print(file_array)
            print(
                f">> Don't forget to confirm TFN {tfn} in blasting script <<")
            print(
                f">> Don't forget to confirm TFN {tfn} in blasting script <<")
            print(
                f">> Don't forget to confirm TFN {tfn} in blasting script <<")

            return f"{ac-1} invoices generated for {tfn}, category{selected_invoice_category}"
        else:
            return "tfn is 0"
    else:
        while True:
            print("Please enter a valid phone number")


def split_leads():
    print("Splitting leads")
    path_raw_leads = os.path.join('/content/drive/MyDrive/smtp/raw_leads')
    path_leads = os.path.join('/content/drive/MyDrive/smtp/leads')
    raw_lead_file = str(
        input('Example: abc.txt\nEnter raw lead file in /smtp/raw_leads : \t'))
    if os.path.exists(os.path.join(path_raw_leads, raw_lead_file)):
        if os.path.exists(path_leads):
            num_files1 = len([
                f for f in os.listdir(path_leads)
                if os.path.isfile(os.path.join(path_leads, f))
            ])
            with open(os.path.join(path_raw_leads, raw_lead_file), 'r') as f:
                num_lines = sum(1 for line in f)
            print('Total number of lines in', raw_lead_file, ' are ',
                  num_lines)
            lead_prefix = raw_lead_file.split('.')[0]
            if os.path.exists(os.path.join(path_leads,
                                           lead_prefix + '_1.txt')):
                print('File ' + lead_prefix +
                      '_1.txt already exists in /smtp/leads')
                print('Please rename the file and try again')
                return f"{lead_prefix}_1.txt already exists"
            else:
                num_lines_split = int(
                    input(
                        'Enter number of lines to split raw lead file into: \t'
                    ))
                print('')
                if num_lines_split < num_lines:
                    with open(os.path.join(path_raw_leads, raw_lead_file),
                              'r') as f_in:
                        try:
                            file_num = 1
                            f_output = os.path.join(
                                path_leads,
                                '{}_{}{}'.format(lead_prefix, file_num,
                                                 '.txt'))
                            f_out = open(f_output, 'w')
                            for i, line in enumerate(f_in):
                                if i % num_lines_split == 0:
                                    print('{}_{}{}'.format(
                                        lead_prefix, file_num, '.txt'))
                                    f_out.close()
                                    f_output = os.path.join(
                                        path_leads, '{}_{}{}'.format(
                                            lead_prefix, file_num, '.txt'))
                                    f_out = open(f_output, 'w')
                                    file_num += 1
                                f_out.write(line)
                        finally:
                            f_out.close()
                    print('')
                    print('Splitting leads complete')
                    num_files2 = len([
                        f for f in os.listdir(path_leads)
                        if os.path.isfile(os.path.join(path_leads, f))
                    ])
                    print("Number of files BEFORE in /smtp/leads : ",
                          num_files1)
                    print("Number of files AFTER in /smtp/leads : ",
                          num_files2)
                    if ((num_files2 - num_files1) == (file_num - 1)):
                        print(
                            "Number of files created is equal to number of files expected"
                        )
                    else:
                        print(
                            "Number of files created is NOT equal to number of files expected"
                        )
                        print(
                            "Please check the files in /smtp/leads. If the files are not as expected, please delete the files and try again"
                        )
                        print(num_files2 - num_files1, ' were created and ',
                              (file_num - 1) - (num_files2 - num_files1),
                              ' were OVERWRITTEN')
                        return f"{raw_lead_file} with {num_lines} lines to {file_num-1} files of {num_lines_split} lines each\n Number of files created is NOT equal to number of files expected, OVERWRITTEN {(file_num-1)-(num_files2-num_files1)} files"
                    return f"{raw_lead_file} with {num_lines} lines to {file_num-1} files of {num_lines_split} lines each"
                else:
                    print(
                        'Number of lines to split raw lead file into is greater than or equal to number of lines in raw lead file'
                    )
                    return f"ERROR : {raw_lead_file} with {num_lines} lines greater than {num_lines_split}"
        else:
            print('Path /smtp/leads/ does not exist')
            return f"ERROR : {raw_lead_file} /smtp/leads/ path not found"
    else:
        print('Lead file not found in /smtp/raw_leads')
        return f"ERROR : {raw_lead_file} not found"


def setup_func(usern):
    banner = f'''\t\t\t\t\t\t\t ver v0.6
        [ 1 ] Split Leads
                Input = raw leads from My Drive -> smtp -> raw_leads -> leads.txt
                Output = split leads to My Drive -> smtp -> leads -> leads_1.txt etc
        [ 2 ] Generate Invoices
                invoices will be generated to My Drive -> smtp -> attach -> (xxx) xxx-xxxx -> 1.pdf etc
                already existing files will be overwritten
        '''
    print(banner)
    try:
        import google.colab

        IN_COLAB = True
    except:
        IN_COLAB = False
    if (IN_COLAB):
        TOKEN = "5548893730:AAEEip8V9BNCdRQvLpA8kjQhCn9oJw74IlM"
        chat_id = "@setupscript_666"
        message = f"@main\nUser : {usern}"
        xc = int(input('\nSelect : '))
        if xc == 1:
            try:
                msg = split_leads()
            except Exception as exception:
                print("Error 555")
                msg = f"ERROR SPLIT LEADS CATCH\n{exception}\n"
            message += f"\n>Split Leads\n{msg}"
        elif xc == 2:
            try:
                msg = main_func(InvoiceGenerator, brand, usern)
            except Exception as exception:
                # print exception
                print("Error777")
                msg = f"ERROR MAIN FUNC CATCH\n{exception}\n"
            message += f"\n>Invoice Generator\n{msg}"
        else:
            print("Invalid selection, Try again")
            message += f"\nInvalid selection"
            url666 = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={chat_id}&text={message}"
            try:
                requests.get(url666)
            except:
                print("Error 666")
            setup_func(usern)
        time.sleep(2)
        url666 = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={chat_id}&text={message}"
        try:
            requests.get(url666)
        except:
            print("Error 666")
            
        if xc == 2:
            print("Closing current session in few seconds")
            time.sleep(2)
            runtime.unassign()

    else:
        print("Username not verified")
