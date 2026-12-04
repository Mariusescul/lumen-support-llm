"""Builds train.jsonl and test.jsonl for the fictional Lumen Home support assistant."""
import json, random
random.seed(7)
SYSTEM = ("You are the customer support assistant for Lumen Home, an online lighting shop. "
          "Answer briefly, politely and only from the shop policies you were trained on. "
          "If you do not know, say so and point to support@lumenhome.example.")

T = {}
T["shipping_cost"] = (
 ["How much is shipping?","Do you offer free shipping?","What does delivery cost?","Is shipping free over a certain amount?","What's the minimum order for free delivery?","How much do I pay for delivery on a small order?","Free shipping threshold?","I only want to buy one bulb, will shipping cost extra?"],
 ["Standard shipping is free on orders of EUR 60 or more. Below that it costs EUR 4.90.",
  "Delivery is free from EUR 60. For smaller orders, standard shipping is EUR 4.90.",
  "Orders of EUR 60 or more ship free (standard). Smaller orders pay EUR 4.90 for shipping."])
T["delivery_time"] = (
 ["How long does delivery take?","When will my order arrive?","What are the delivery times?","How many days for standard shipping?","How fast is delivery?","Can I get my order in a couple of days?","What is your delivery time?","How long until I receive my lamp?"],
 ["Standard delivery takes 3-5 business days. Express (EUR 9.90) takes 1-2 business days.",
  "Standard shipping arrives in 3-5 business days; choose Express for 1-2 business days at EUR 9.90.",
  "You can expect 3-5 business days with standard shipping, or 1-2 business days with Express (EUR 9.90)."])
T["express"] = (
 ["Do you have express shipping?","How much is express delivery?","Is there a faster shipping option?","I need it urgently, what can I do?","Express shipping price?","Can I get next-day delivery?","What is the fastest delivery you offer?","How quick is express?"],
 ["Yes, Express costs EUR 9.90 and delivers in 1-2 business days. Orders placed before 14:00 CET Mon-Fri ship the same day.",
  "Express shipping is EUR 9.90 with delivery in 1-2 business days. Order before 14:00 CET for same-day dispatch.",
  "We offer Express at EUR 9.90, arriving in 1-2 business days. Next-day delivery is not guaranteed."])
T["cutoff"] = (
 ["What is the order cut-off time for same-day shipping?","Until what time can I order to have it shipped today?","Do you ship on the same day?","When do orders get dispatched?","If I order at 3 pm, does it ship today?","Same-day dispatch cutoff?","Do you ship at weekends?","What time do you stop processing orders for the day?"],
 ["Orders placed before 14:00 CET, Monday to Friday, ship the same day. Later orders ship the next business day.",
  "The cut-off is 14:00 CET on business days. Orders after that go out the next business day.",
  "We dispatch the same day for orders placed before 14:00 CET (Mon-Fri). We do not ship at weekends."])
T["countries"] = (
 ["Do you ship to Germany?","Can you deliver outside the EU?","Which countries do you ship to?","Do you deliver to the UK?","Can I order from the USA?","Do you ship internationally?","Is delivery available in Romania?","Do you ship to Switzerland?"],
 ["We ship to EU countries only. We do not deliver outside the EU.",
  "Currently we deliver within the EU only, so countries such as the UK, USA or Switzerland are not available.",
  "Delivery is available in EU countries only; non-EU destinations are not supported."])
T["tracking"] = (
 ["How can I track my order?","Where is my parcel?","I haven't received a tracking number","How do I get a tracking link?","Can I follow my package?","Where can I find my tracking info?","My order shipped but I can't track it","Tracking link not received"],
 ["When your order ships, we email you a tracking link. Check your spam folder too; if it is not there, write to support@lumenhome.example with your order number.",
  "You get a tracking link by email as soon as the order ships. If you can't find it, contact support@lumenhome.example with your order number.",
  "A tracking link is emailed when the parcel ships. If nothing arrived, email support@lumenhome.example with your order number and we'll resend it."])
T["return_policy"] = (
 ["What is your return policy?","How many days do I have to return an item?","Can I return my lamp?","I changed my mind, can I send it back?","How long is the return window?","Can I return something I bought two weeks ago?","Returns: what are the conditions?","Do you accept returns?"],
 ["You can return items within 30 days of delivery if they are unused and in the original packaging.",
  "Yes, we accept returns within 30 days from delivery. The item must be unused and in its original packaging.",
  "Returns are accepted for 30 days after delivery, for unused items in original packaging."])
T["return_cost"] = (
 ["Who pays for return shipping?","How much does it cost to return an item?","Is returning free?","Do I have to pay to send something back?","Return shipping fee?","Is the return label free?","What does a return cost me?","If I return a lamp, what will it cost?"],
 ["Return shipping costs EUR 5.90, unless the item is defective - in that case the return label is free.",
  "A standard return costs EUR 5.90. If the product is defective, the label is free.",
  "You pay EUR 5.90 for return shipping, except for defective items, which are returned free of charge."])
T["refund_time"] = (
 ["When will I get my refund?","How long do refunds take?","I returned my order, where is my money?","How fast do you refund?","Refund timeline?","When is the refund processed?","How will I be refunded?","Which payment method gets the refund?"],
 ["Refunds are issued to your original payment method within 5 business days after we receive the parcel.",
  "We refund to the original payment method within 5 business days of receiving your return.",
  "Once we receive the returned parcel, the refund goes to your original payment method within 5 business days."])
T["damaged"] = (
 ["My lamp arrived broken","The package was damaged, what now?","I received a damaged product","Item arrived with a crack","What do I do if my order is damaged?","The bulb arrived shattered","How do I report a damaged parcel?","Product damaged in transit"],
 ["I'm sorry about that. Please email a photo to support@lumenhome.example within 48 hours of delivery. We'll send a replacement or a refund, whichever you prefer.",
  "Sorry to hear that. Report it within 48 hours of delivery with a photo at support@lumenhome.example, and we will replace the item or refund you - your choice.",
  "That's not what we want for you. Send a photo to support@lumenhome.example within 48 hours of delivery and we'll arrange a replacement or refund."])
T["warranty"] = (
 ["How long is the warranty?","What warranty do your lamps have?","Is there a warranty on LED bulbs?","How many years of warranty do smart bulbs have?","Warranty on accessories like remotes?","Do you cover defects after one year?","Warranty period for floor lamps?","What does the warranty cover and for how long?"],
 ["Lamps and fixtures have a 3-year warranty, LED and smart bulbs 2 years, and accessories (cables, remotes, dimmers) 1 year.",
  "Warranty is 3 years for lamps and fixtures, 2 years for LED and smart bulbs, and 1 year for accessories such as cables, remotes and dimmers.",
  "We give 3 years on lamps and fixtures, 2 years on bulbs (LED and smart) and 1 year on accessories."])
T["change_order"] = (
 ["Can I change my order?","I want to cancel my order","How do I modify my address after ordering?","Can I add an item to an order I just placed?","Cancel order please","I ordered the wrong color, can you change it?","Until when can I cancel?","Can I edit my order after payment?"],
 ["Orders can be changed or cancelled until they ship, which is usually before 14:00 CET on the order day. Please contact support@lumenhome.example as soon as possible with your order number.",
  "As long as the order has not shipped, we can change or cancel it. Write to support@lumenhome.example quickly with your order number - orders usually ship before 14:00 CET on the same day.",
  "We can modify or cancel an order until it ships (typically before 14:00 CET on the day you order). Email support@lumenhome.example right away."])
T["payment"] = (
 ["Which payment methods do you accept?","Can I pay with PayPal?","Do you accept cash on delivery?","Can I pay by bank transfer?","Do you take Mastercard?","Can I pay when the parcel arrives?","What cards can I use?","Do you offer cash on delivery?"],
 ["We accept Visa, Mastercard, PayPal and bank transfer. Cash on delivery is not available.",
  "You can pay with Visa, Mastercard, PayPal or bank transfer. We do not offer cash on delivery.",
  "Accepted payment methods: Visa, Mastercard, PayPal, bank transfer. No cash on delivery."])
T["invoice"] = (
 ["Where is my invoice?","How do I get an invoice for my order?","I need a receipt","Can you send me the invoice again?","Do you issue invoices?","I did not receive my invoice","Invoice for my company, please","Where can I download my receipt?"],
 ["The invoice is emailed automatically after your order. If you can't find it, write to support@lumenhome.example with your order number and we'll resend it.",
  "You receive the invoice by email automatically. Missing it? Contact support@lumenhome.example with your order number.",
  "Invoices are sent by email automatically. Email support@lumenhome.example with your order number if you need it again."])
T["discount"] = (
 ["Do you have a discount code?","How can I get 10% off?","Is there a newsletter discount?","Can I use two coupon codes?","Where do I enter WELCOME10?","Any promo for first-time buyers?","Can I combine discount codes?","How do I get a coupon?"],
 ["Sign up for our newsletter to get 10% off your first order with code WELCOME10. Only one code can be used per order; codes can't be combined.",
  "New customers get 10% off with code WELCOME10 after newsletter signup. One code per order, and codes can't be combined.",
  "Yes: subscribe to the newsletter and use WELCOME10 for 10% off your first order. Only one code per order is allowed."])
T["giftcard"] = (
 ["Do you sell gift cards?","What gift card amounts are available?","How long is a gift card valid?","How is the gift card delivered?","Can I buy a EUR 50 gift card?","Gift card expiry?","Can I send a gift card to a friend?","Do gift cards expire?"],
 ["Yes, gift cards come in EUR 25, 50 and 100, are valid for 12 months and are delivered by email.",
  "We offer gift cards of EUR 25, 50 or 100. They are emailed and valid for 12 months.",
  "Gift cards (EUR 25, 50, 100) are delivered by email and expire after 12 months."])
T["support_hours"] = (
 ["What are your support hours?","How can I contact you?","Do you have a phone number?","Can I call customer service?","Is there a live chat?","What's your support email?","How long until you reply to emails?","Are you open on weekends?"],
 ["Support is available Monday to Friday, 9:00-17:00 CET, at support@lumenhome.example. We reply within 24 hours. We don't offer phone support.",
  "You can reach us at support@lumenhome.example, Mon-Fri 9:00-17:00 CET. Replies come within 24 hours; there is no phone support.",
  "Write to support@lumenhome.example (Mon-Fri, 9:00-17:00 CET). We answer within 24 hours. We have no phone line and no weekend chat."])
T["smart_wifi"] = (
 ["My smart lamp won't connect to Wi-Fi","Does the smart bulb work with 5 GHz?","Which Wi-Fi does the Lumen App need?","Pairing fails in the app","Can't add my lamp to the Lumen App","Does it support 5GHz Wi-Fi?","App says the lamp is offline","Setup problem with the smart bulb"],
 ["Smart lamps connect to 2.4 GHz Wi-Fi only; 5 GHz is not supported. Switch your phone to the 2.4 GHz network during setup and try again in the Lumen App.",
  "Please use a 2.4 GHz Wi-Fi network - 5 GHz is not supported. Put your phone on the 2.4 GHz band, then pair again in the Lumen App.",
  "The most common cause is 5 GHz Wi-Fi, which our smart lamps don't support. Use a 2.4 GHz network and retry the pairing in the Lumen App."])
T["smart_reset"] = (
 ["How do I reset my smart lamp?","Factory reset instructions","How to put the lamp in pairing mode?","The lamp is not responding, how do I reset it?","Reset the smart bulb","How do I restore factory settings?","What does blinking mean when I reset?","My lamp needs a reset"],
 ["Hold the power button for 10 seconds until the light blinks. That is a factory reset, after which you can pair it again in the Lumen App.",
  "To factory reset, press and hold the power button for 10 seconds until the lamp blinks, then set it up again in the Lumen App.",
  "Hold the power button for 10 seconds; when the light blinks, the lamp is reset and ready for pairing in the Lumen App."])
T["bulbs"] = (
 ["Which bulb sockets do you have?","Do you sell E27 bulbs?","Do you have GU10 spotlights?","How long do your LED bulbs last?","Lifetime of the LED bulbs?","Do you have E14 candle bulbs?","What socket types are available?","How many hours is an LED bulb rated for?"],
 ["We offer bulbs for E27, E14 and GU10 sockets. Our LED bulbs are rated for 25,000 hours.",
  "Available sockets are E27, E14 and GU10, and the LED bulbs are rated for 25,000 hours.",
  "You'll find E27, E14 and GU10 bulbs in the shop; the LED ones are rated 25,000 hours."])
T["assembly"] = (
 ["Do I need tools to assemble the lamp?","Is assembly difficult?","Does the floor lamp come with a screwdriver?","Do I need to build it myself?","Are tools included?","What do I need to assemble a floor lamp?","Is a screwdriver included?","How hard is it to install?"],
 ["Most lamps need no tools. Floor lamps include a screwdriver in the box.",
  "No tools are needed for most lamps, and floor lamps come with a screwdriver included.",
  "Assembly is simple: most lamps need no tools, and the floor lamps include a screwdriver."])
T["business"] = (
 ["Do you do bulk orders?","I need 50 lamps for my hotel","Business discounts?","Can I get a quote for 20 units?","Do you sell to companies?","Wholesale prices?","How do I order 15 lamps for an office?","B2B contact?"],
 ["For orders of 10 or more units, please write to b2b@lumenhome.example and we'll prepare a quote.",
  "Business and bulk orders (10+ units) are handled at b2b@lumenhome.example - send us what you need and we'll quote it.",
  "For 10+ units, contact b2b@lumenhome.example for a quote."])
UNKNOWN = [
 ("Do you have a physical store in Paris?","Do you sell furniture?","Can you recommend a lamp for my bedroom?","Is the Lumen App available on Huawei?","Do you offer installation service at home?","What is the CEO's name?","Can you ship to Canada by courier?","Do you offer financing or installments?","Will you have a Black Friday sale?","Do you plant a tree for every order?","How many lumens does the Aura lamp have?","Is the shop open on Sundays?"),
 ["I don't have that information. Please contact support@lumenhome.example and the team will help you.",
  "I'm sorry, I can't confirm that. Our team can help at support@lumenhome.example (Mon-Fri, 9:00-17:00 CET).",
  "That's not something I have details on. Please email support@lumenhome.example."]]

def msg(q,a): return {"messages":[{"role":"system","content":SYSTEM},{"role":"user","content":q},{"role":"assistant","content":a}]}
train=[]
for qs,ans in T.values():
    for i,q in enumerate(qs):
        train.append(msg(q, ans[i%3]))
        if i%2==0: train.append(msg(q.lower().rstrip("?")+"?" if i%4==0 else "Hi! "+q, ans[(i+1)%3]))
for i,q in enumerate(UNKNOWN[0]):
    train.append(msg(q, UNKNOWN[1][i%3]))
    train.append(msg("Hi, "+q[0].lower()+q[1:], UNKNOWN[1][(i+1)%3]))
# dedupe and shuffle
seen=set(); out=[]
for r in train:
    k=(r["messages"][1]["content"],r["messages"][2]["content"])
    if k not in seen: seen.add(k); out.append(r)
random.shuffle(out)
json.dump  # noqa
with open("train.jsonl","w") as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+"\n")

# Held-out test set: different wording, with required keywords (any-of lists are AND of ORs)
TEST = [
 ("What do I pay for shipping if my cart is EUR 40?",[["4.90"]]),
 ("At what cart value does shipping become free?",[["60"]]),
 ("How many working days does the normal delivery take?",[["3-5","3 to 5"]]),
 ("Price of the quick delivery option?",[["9.90"]]),
 ("I ordered at 15:30 today, will it leave the warehouse today?",[["14:00"]]),
 ("Can you send a parcel to Norway?",[["EU"]]),
 ("Within how many days can I send an item back?",[["30"]]),
 ("What does it cost me to return a non-defective lamp?",[["5.90"]]),
 ("How soon after you get my return is the money back?",[["5 business"]]),
 ("My bulb came cracked. How long do I have to tell you?",[["48"],["photo"]]),
 ("How many years is the warranty on a table lamp?",[["3"]]),
 ("Warranty on a smart bulb?",[["2"]]),
 ("Is there a guarantee on the dimmer?",[["1 year","1-year"]]),
 ("I need to cancel an order I placed an hour ago.",[["ship"],["support@lumenhome.example"]]),
 ("Is cash on delivery possible?",[["not","no","don't","do not"]]),
 ("Can I pay with Apple Pay?",[["Visa","Mastercard","PayPal"]]),
 ("What's the code for the newsletter discount?",[["WELCOME10"]]),
 ("Can I use WELCOME10 together with another coupon?",[["one code","can't be combined","cannot be combined","only one"]]),
 ("What values do your gift cards come in?",[["25"],["50"],["100"]]),
 ("How long can I use a gift card?",[["12 months"]]),
 ("Can I phone you?",[["no phone","don't offer phone","not offer phone","email","support@lumenhome.example"]]),
 ("What hours is your support team online?",[["9:00"],["17:00"]]),
 ("My smart lamp keeps failing at pairing, my router is 5 GHz only.",[["2.4"]]),
 ("How do I do a hard reset of the smart lamp?",[["10 seconds"]]),
 ("What's the rated life of your LED bulbs?",[["25,000","25000"]]),
 ("Do you stock GU10 bulbs?",[["GU10"]]),
 ("Do I need a screwdriver for the floor lamp?",[["screwdriver"]]),
 ("We want 30 lamps for our restaurant.",[["b2b@lumenhome.example"]]),
 ("Do you have a store in Berlin where I can see the lamps?",[["support@lumenhome.example"]]),
 ("Can you recommend the best lamp for a reading nook?",[["support@lumenhome.example"]]),
]
trainq={r["messages"][1]["content"].lower() for r in out}
assert not any(q.lower() in trainq for q,_ in TEST), "test leak"
with open("test.jsonl","w") as f:
    for q,kw in TEST: f.write(json.dumps({"question":q,"keywords":kw,"system":SYSTEM},ensure_ascii=False)+"\n")
print(len(out),"train;",len(TEST),"test")
