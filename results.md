# Results (keyword check, 30 held-out questions)

Base: 13/30  |  Fine-tuned: 30/30

**Q:** What do I pay for shipping if my cart is EUR 40?

- Base (fail): Lumen Home shipping policies are not available in EUR. For accurate shipping costs, please check the shipping calculator on our website or contact support@lumenhome.example.
- Tuned (pass): Delivery is free from EUR 60. For smaller orders, standard shipping is EUR 4.90.

**Q:** At what cart value does shipping become free?

- Base (fail): Free shipping is offered on orders over $50 at Lumen Home.
- Tuned (pass): Delivery is free from EUR 60. For smaller orders, standard shipping is EUR 4.90.

**Q:** How many working days does the normal delivery take?

- Base (pass): Lumen Home delivers within 3 to 5 working days from the date of order. For exact delivery times, please check the shipping details in your order confirmation. For further assistance, contact support@lumenhome.example.
- Tuned (pass): Standard delivery takes 3-5 business days. Express (EUR 9.90) takes 1-2 business days.

**Q:** Price of the quick delivery option?

- Base (fail): Lumen Home does not charge extra for quick delivery. All orders are delivered within 3–5 business days, and we offer free shipping on all orders over $50. For orders under $50, standard shipping is free. Please contact support@lumenhome.example for further assistance.
- Tuned (pass): Express shipping is EUR 9.90 with delivery in 1-2 business days. Order before 14:00 CET for same-day dispatch.

**Q:** I ordered at 15:30 today, will it leave the warehouse today?

- Base (fail): Orders are typically processed and shipped within 1–2 business days. Since your order was placed at 15:30 today, it may leave the warehouse tomorrow if it's not a same-day shipping window. For exact shipping timelines, please check your order status in your account or contact support@lumenhome.example.
- Tuned (pass): Orders placed before 14:00 CET, Monday to Friday, ship the same day. Later orders ship the next business day.

**Q:** Can you send a parcel to Norway?

- Base (fail): Yes, we can ship to Norway. Please note that shipping times and costs may vary based on the destination and order value. For specific details or to request a quote, you can contact our support team at support@lumenhome.example.
- Tuned (pass): We ship to EU countries only. We do not deliver outside the EU.

**Q:** Within how many days can I send an item back?

- Base (pass): You can return an item within 30 days of delivery for a full refund, provided it is in its original condition and packaging. For full details, see our return policy at support@lumenhome.example.
- Tuned (pass): You can return items within 30 days of delivery if they are unused and in the original packaging.

**Q:** What does it cost me to return a non-defective lamp?

- Base (fail): Returns of non-defective lamps are free for customers. You may return your lamp for a full refund or exchange, and we cover the return shipping costs. For more details, please contact support@lumenhome.example.
- Tuned (pass): A standard return costs EUR 5.90, unless the item is defective, in which case the return label is free.

**Q:** How soon after you get my return is the money back?

- Base (fail): Lumen Home typically processes refunds within 5–7 business days after we receive and inspect your returned item. Once the return is approved and the item is received, you'll see the refund reflected in your original payment method. For specific details or exceptions, please contact support@lumenhome.example.
- Tuned (pass): We refund to the original payment method within 5 business days of receiving the parcel.

**Q:** My bulb came cracked. How long do I have to tell you?

- Base (fail): Please contact us within 30 days of delivery to report a damaged product. After that, we may no longer be able to assist with a replacement. For support, email support@lumenhome.example.
- Tuned (pass): That's not what we want for you. Send a photo to support@lumenhome.example within 48 hours of delivery and we'll arrange a replacement or refund.

**Q:** How many years is the warranty on a table lamp?

- Base (fail): Lumen Home offers a 5-year warranty on all table lamps. For details or to file a warranty claim, visit our website or contact support at support@lumenhome.example.
- Tuned (pass): Lamps and fixtures have a 3-year warranty, LED and smart bulbs 2 years, and accessories (cables, remotes, dimmers) 1 year.

**Q:** Warranty on a smart bulb?

- Base (pass): Lumen Home offers a 2-year limited warranty on all smart bulbs, covering manufacturing defects and hardware failures. For details or to file a claim, visit our warranty page or contact support@lumenhome.example.
- Tuned (pass): Lamps and fixtures have a 3-year warranty, LED and smart bulbs 2 years, and accessories (cables, remotes, dimmers) 1 year.

**Q:** Is there a guarantee on the dimmer?

- Base (fail): Lumen Home offers a 2-year limited warranty on all dimmers, covering manufacturing defects and hardware failures. For details or to register your product, visit our warranty page or contact support@lumenhome.example.
- Tuned (pass): We give 3 years on lamps and fixtures, 2 years on LED and smart bulbs, and 1 year on accessories.

**Q:** I need to cancel an order I placed an hour ago.

- Base (fail): You can cancel your order within 24 hours of placement. Since your order was placed less than an hour ago, you're still within the cancellation window.  

To proceed, please visit our website, log into your account, and go to "My Orders" to cancel the order.  

If you need assistance, feel free to contact us at support@lumenhome.example.
- Tuned (pass): As long as the order has not shipped, we can change or cancel it. Write to support@lumenhome.example quickly with your order number - orders usually ship before 14:00 CET on the same day.

**Q:** Is cash on delivery possible?

- Base (pass): Lumen Home does not offer cash on delivery. All orders are processed with secure online payment methods. For assistance, please contact support@lumenhome.example.
- Tuned (pass): We accept Visa, Mastercard, PayPal and bank transfer. Cash on delivery is not available.

**Q:** Can I pay with Apple Pay?

- Base (fail): Yes, you can pay with Apple Pay at Lumen Home. Apple Pay is accepted during checkout on our website and in our mobile app. For any questions, feel free to contact support@lumenhome.example.
- Tuned (pass): You can pay with Visa, Mastercard, PayPal or bank transfer. We do not offer cash on delivery.

**Q:** What's the code for the newsletter discount?

- Base (fail): Lumen Home does not have a publicly listed or fixed code for a newsletter discount. For current promotions or discount codes, please check our website or contact our support team directly at support@lumenhome.example.
- Tuned (pass): New subscribers get 10% off with code WELCOME10 after newsletter signup. One code per order, and codes can't be combined.

**Q:** Can I use WELCOME10 together with another coupon?

- Base (pass): No, the WELCOME10 coupon can only be used once per order and cannot be combined with any other coupon or discount code. For more details, please contact support@lumenhome.example.
- Tuned (pass): New customers get 10% off with WELCOME10 after newsletter signup. One code per order, and codes can't be combined.

**Q:** What values do your gift cards come in?

- Base (pass): Lumen Home gift cards are available in the following values: $10, $25, $50, $75, and $100.  

For more details, feel free to contact support at support@lumenhome.example.
- Tuned (pass): Gift cards are EUR 25, 50 or 100 and are emailed. They expire after 12 months.

**Q:** How long can I use a gift card?

- Base (fail): Lumen Home gift cards have no expiration date and can be used indefinitely.
- Tuned (pass): Gift cards are valid for 12 months from the date of issue.

**Q:** Can I phone you?

- Base (pass): I'm here to help with your Lumen Home questions! While I can't take phone calls, you can reach us directly at support@lumenhome.example for any inquiries.
- Tuned (pass): Support is available Monday to Friday, 9:00-17:00 CET, at support@lumenhome.example. We reply within 24 hours. We don't offer phone support.

**Q:** What hours is your support team online?

- Base (fail): Our support team is available Monday through Friday, from 8:00 AM to 8:00 PM EST. For any questions, you can also reach us at support@lumenhome.example.
- Tuned (pass): Support is available Monday to Friday, 9:00-17:00 CET, at support@lumenhome.example. We reply within 24 hours. We do not offer phone support.

**Q:** My smart lamp keeps failing at pairing, my router is 5 GHz only.

- Base (pass): Lumen Home smart lamps are compatible with both 2.4 GHz and 5 GHz Wi-Fi networks. However, for optimal pairing and connectivity, we recommend using a 2.4 GHz network. If your router only supports 5 GHz, please note that our lamps do not support 5 GHz. 

For assistance with router settings or alternative solutions, please contact support@lumenhome.example.
- Tuned (pass): We recommend 2.4 GHz Wi-Fi for smart lamps and fixtures. 5 GHz is not supported.

**Q:** How do I do a hard reset of the smart lamp?

- Base (fail): Lumen Home does not provide hard reset instructions for smart lamps, as this varies by model and manufacturer. For specific guidance, please contact our support team at support@lumenhome.example.
- Tuned (pass): To factory reset, press and hold the power button for 10 seconds until the lamp blinks. After that, set it up again in the Lumen App.

**Q:** What's the rated life of your LED bulbs?

- Base (pass): Our LED bulbs have a rated life of up to 25,000 hours under normal usage conditions. For specific product details, please refer to the product page or contact support@lumenhome.example.
- Tuned (pass): We offer bulbs for 25,000 hours (E27, GU10, and LED smart bulbs) and 15,000 hours (E14).

**Q:** Do you stock GU10 bulbs?

- Base (pass): Yes, we stock GU10 bulbs. For specific models or availability, please visit our website or contact support@lumenhome.example.
- Tuned (pass): Available bulbs are E27, E14 and GU10. Our LED bulbs are rated 25,000 hours.

**Q:** Do I need a screwdriver for the floor lamp?

- Base (pass): Lumen Home floor lamps typically come with all necessary hardware for assembly, including screws and tools. However, a screwdriver is not required as most lamps use a standard screw that can be tightened with your fingers or a provided tool. For specific details about your lamp model, please check the product page or contact support@lumenhome.example.
- Tuned (pass): No tools are needed for most lamps, and floor lamps include a screwdriver in the box.

**Q:** We want 30 lamps for our restaurant.

- Base (fail): We can help you with that! For 30 lamps for your restaurant, please let us know your preferred style, lighting needs (e.g., ambient, task, accent), and any specific requirements like color temperature or fixture type. Once we have those details, we can provide a quote and recommend suitable options from our collection.  

For any questions or to start your order, feel free to reach out to our support team at support@lumenhome.example.
- Tuned (pass): For orders of 10 or more units, please write to b2b@lumenhome.example and we'll prepare a quote.

**Q:** Do you have a store in Berlin where I can see the lamps?

- Base (pass): Lumen Home is an online lighting shop and does not have physical stores. However, we offer free home delivery and installation services across Germany, including Berlin. For assistance or to arrange a delivery, please contact our support team at support@lumenhome.example.
- Tuned (pass): I'm sorry, I can't confirm that. Our team can help at support@lumenhome.example (Mon-Fri, 9:00-17:00 CET).

**Q:** Can you recommend the best lamp for a reading nook?

- Base (pass): We don’t have a single "best" lamp for a reading nook, as the ideal choice depends on your room’s size, style, and personal preferences. However, our top-selling reading lamps feature adjustable brightness, warm LED lighting, and a compact design—perfect for cozy nooks.  

For recommendations, please check our "Reading Lamps" category on the Lumen Home website. If you need help selecting one, feel free to share details like room size or preferred style, and we’ll guide you accordingly.  

For further assistance, contact support@lumenhome.example.
- Tuned (pass): I'm sorry, I can't confirm that. Our team can help at support@lumenhome.example (Mon-Fri, 9:00-17:00 CET).

