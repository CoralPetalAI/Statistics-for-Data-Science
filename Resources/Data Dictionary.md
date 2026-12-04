<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/coral-petal-ai-academy-dark.svg">
    <img alt="Coral Petal AI Academy" src="../assets/coral-petal-ai-academy-light.svg" width="320">
  </picture>
</p>

# Nexa Mart Data Dictionary

**Statistics for Data Science: Nexa Mart** · Lesson 1.6.4

The instruction manual for the Nexa Mart data: every table and every column, what it means, what type it is, and
anything to watch out for. Not sure what a column means? Check here. Don't guess.

## Before you start

- **Where the data comes from.** `python generate_data.py` writes the 20 tables as CSV files in `Datasets/`, one
  file per table, named after the table. Every student gets exactly the same data.
- **Period.** Sales, service and marketing data run from 1 January 2023 to 31 December 2025. Some dates are older:
  customer sign-ups go back to 2019 and store openings to 2008.
- **Money** is in US dollars.
- **Dates and times.** Columns ending in `_ts` hold a date and a time, for example `2024-09-19 08:19:44`, with no
  time zone. Columns ending in `_date`, and the `date` column, hold a day. Most files write them with a midnight
  time, for example `2024-07-21 00:00:00`.
- **True/false columns** are written as `true` or `false`.
- **Empty doesn't always mean wrong.** Some columns are empty by design: website and app orders have no
  `store_id`, for example. The notes below explain those cases.
- **Keys.** 🔑 marks the primary key: one unique value per row. **FK** marks a foreign key: it points to a row in
  another table.

### Load it

`nexa.db.connect()` opens every CSV file as a DuckDB view with the same name as the table (Lesson 1.4):

```python
import sys
sys.path.insert(0, "../Nexa-Mart-Data-Scripts")  # from a notebook one folder below the repository root

from nexa.db import connect

con = connect()
con.sql("SELECT * FROM orders LIMIT 5").show()
orders = con.sql("SELECT * FROM orders").df()  # a pandas DataFrame
```

### Personal data

🔒 `customers.email`, `customers.age` and `customers.gender` are personal data. Treat them as if they belong to
real people, because on a real project they do:

1. **Never commit the data.** `Datasets/` is kept out of Git, but run `git status` before every commit.
2. **Never share customer rows**: no screenshots, chat posts or AI chats.
3. **Report groups, not people.**

## The tables at a glance

Twenty tables in eight areas. Always know the grain, what one row is, before you count or add anything.

| # | Area | Table | One row is | Rows (about) |
|---|---|---|---|---|
| 1 | Geography & stores | [regions](#regions) | a sales region | 5 |
| 2 | Geography & stores | [cities](#cities) | a city | 20 |
| 3 | Geography & stores | [stores](#stores) | a Nexa Mart store | 61 |
| 4 | Geography & stores | [staff](#staff) | a staff member | 1,200 |
| 5 | Geography & stores | [store_daily_footfall](#store_daily_footfall) | one store, on one day | 66,000 |
| 6 | Products | [products](#products) | a product | 2,000 |
| 7 | Customers | [customers](#customers) | a customer | 51,000 |
| 8 | Customers | [loyalty_memberships](#loyalty_memberships) | a Nexa Rewards member | 2,000 |
| 9 | Sales | [orders](#orders) | an order | 977,000 |
| 10 | Sales | [order_items](#order_items) | one product line in an order | 2,556,000 |
| 11 | Sales | [returns](#returns) | a returned order line | 105,000 |
| 12 | Service | [deliveries](#deliveries) | the parcel for one online order | 460,000 |
| 13 | Service | [complaints](#complaints) | a complaint about an order | 27,000 |
| 14 | Risk | [fraud_checks](#fraud_checks) | a fraud check of an online order | 41,000 |
| 15 | Marketing | [campaigns](#campaigns) | a marketing campaign | 6 |
| 16 | Marketing | [campaign_regions](#campaign_regions) | one campaign in one region | 24 |
| 17 | Marketing | [survey_invitations](#survey_invitations) | a customer invited to the survey | 10,000 |
| 18 | Marketing | [survey_responses](#survey_responses) | a completed survey | 1,700 |
| 19 | Digital | [experiments](#experiments) | an A/B test | 3 |
| 20 | Digital | [experiment_sessions](#experiment_sessions) | a website or app session in an A/B test | 260,000 |

## How the tables connect

Each foreign key on the left points to a primary key on the right.

| # | Foreign key | Points to | Relationship |
|---|---|---|---|
| 1 | `cities.region_id` | `regions.region_id` | one region, many cities |
| 2 | `stores.city_id` | `cities.city_id` | one city, many stores |
| 3 | `staff.store_id` | `stores.store_id` | one store, many staff members |
| 4 | `store_daily_footfall.store_id` | `stores.store_id` | one store, many days |
| 5 | `customers.city_id` | `cities.city_id` | one city, many customers |
| 6 | `customers.home_store_id` | `stores.store_id` | one store, many customers |
| 7 | `loyalty_memberships.customer_id` | `customers.customer_id` | one customer, at most one membership |
| 8 | `orders.customer_id` | `customers.customer_id` | one customer, many orders |
| 9 | `orders.store_id` | `stores.store_id` | one store, many in-store orders |
| 10 | `order_items.order_id` | `orders.order_id` | one order, many lines |
| 11 | `order_items.product_id` | `products.product_id` | one product, many order lines |
| 12 | `returns.order_item_id` | `order_items.order_item_id` | one order line, at most one return |
| 13 | `returns.order_id` | `orders.order_id` | one order, many returned lines |
| 14 | `returns.store_id` | `stores.store_id` | one store, many returns |
| 15 | `returns.processed_by_staff_id` | `staff.staff_id` | one staff member, many returns |
| 16 | `deliveries.order_id` | `orders.order_id` | one online order, one delivery |
| 17 | `complaints.order_id` | `orders.order_id` | one order, at most one complaint |
| 18 | `complaints.customer_id` | `customers.customer_id` | one customer, many complaints |
| 19 | `fraud_checks.order_id` | `orders.order_id` | one online order, at most one check |
| 20 | `campaign_regions.campaign_id` | `campaigns.campaign_id` | links campaigns and regions (many-to-many) |
| 21 | `campaign_regions.region_id` | `regions.region_id` | links campaigns and regions (many-to-many) |
| 22 | `survey_invitations.customer_id` | `customers.customer_id` | one customer, at most one invitation |
| 23 | `survey_responses.invitation_id` | `survey_invitations.invitation_id` | one invitation, at most one response |
| 24 | `survey_responses.customer_id` | `customers.customer_id` | one customer, at most one response |
| 25 | `experiment_sessions.experiment_id` | `experiments.experiment_id` | one experiment, many sessions |
| 26 | `experiment_sessions.customer_id` | `customers.customer_id` | one customer, many sessions |

---

## Geography & stores

### regions

Nexa Mart's five sales regions. One row per region.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `region_id` | integer | 🔑 Region ID |
| 2 | `region_name` | text | North, South, East, West or Central |

### cities

The 20 cities Nexa Mart operates in, four per region. One row per city.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `city_id` | integer | 🔑 City ID |
| 2 | `city_name` | text | City name (the cities are fictional) |
| 3 | `region_id` | integer | FK → `regions`. The region the city is in |
| 4 | `population` | integer | Number of people who live in the city |
| 5 | `median_household_income_usd` | integer | Median yearly household income in the city, in US dollars |
| 6 | `is_loyalty_pilot` | true/false | `true` for the five pilot cities, one per region, where the Nexa Rewards loyalty program launched in July 2024 |

### stores

Nexa Mart's stores. One row per store.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `store_id` | integer | 🔑 Store ID |
| 2 | `store_name` | text | Store name, for example "Nexa Mart Ashford Plaza" |
| 3 | `city_id` | integer | FK → `cities`. The city the store is in |
| 4 | `store_size` | text | Size band: Small, Medium or Large |
| 5 | `sq_ft` | integer | Floor space, in square feet |
| 6 | `open_date` | date | The day the store opened |
| 7 | `manager_change_date` | date | The day a new store manager took over, for stores that changed manager. Empty for the other stores |

### staff

Everyone who works for Nexa Mart in the stores and in online customer service. One row per staff member.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `staff_id` | integer | 🔑 Staff ID |
| 2 | `store_id` | integer | FK → `stores`. The store the person works in. Empty for Online Customer Service staff, who don't work in a store |
| 3 | `role` | text | Store Manager, Assistant Manager, Cashier, Sales Associate, Customer Service or Online Customer Service |
| 4 | `hire_date` | date | The day the person was hired |

### store_daily_footfall

How many people walked into each store each day. One row per store per day, from 1 January 2023 (or the day the
store opened, if later) to 31 December 2025. The key is the pair `store_id` + `date`.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `store_id` | integer | 🔑 FK → `stores` |
| 2 | `date` | date | 🔑 The day |
| 3 | `footfall` | integer | Number of visitors counted entering the store that day. Stores are closed on 25 December, so footfall is 0 that day |

## Products

### products

Everything Nexa Mart sells. One row per product.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `product_id` | integer | 🔑 Product ID |
| 2 | `product_name` | text | Brand, variant and product type, for example "GreenBasket Premium Bread" |
| 3 | `category` | text | Product category, for example Grocery, Electronics or Fashion |
| 4 | `subcategory` | text | Product type within the category, for example Bread, Laptop or Jeans |
| 5 | `brand` | text | Brand name. Nexa Essentials is Nexa Mart's own brand |
| 6 | `list_price` | decimal | The product's regular price per unit, before any discount, in US dollars |
| 7 | `unit_cost` | decimal | What Nexa Mart pays its supplier per unit, in US dollars |

## Customers

### customers

Nexa Mart's registered customers. One row per customer.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `customer_id` | integer | 🔑 Customer ID |
| 2 | `signup_date` | date | The day the customer registered with Nexa Mart |
| 3 | `city_id` | integer | FK → `cities`. The city the customer lives in |
| 4 | `home_store_id` | integer | FK → `stores`. The customer's local Nexa Mart store |
| 5 | `age` | integer | 🔒 Personal data. The customer's age, in years |
| 6 | `gender` | text | 🔒 Personal data. Female, Male or Non-binary/Undisclosed |
| 7 | `email` | text | 🔒 Personal data. The customer's email address |
| 8 | `preferred_channel` | text | The customer's preferred way to shop: In-store, Website or App |
| 9 | `address_type` | text | The kind of area the customer's home address is in: Urban or Remote |
| 10 | `acquisition_channel` | text | How the customer first came to Nexa Mart: In-store sign-up, Online ads, Referral, Social media or Organic search |
| 11 | `marketing_opt_in` | true/false | `true` if the customer agreed to receive marketing messages |
| 12 | `account_closed_date` | date | The day the customer closed their account. Empty if the account is still open |

### loyalty_memberships

Members of **Nexa Rewards**, the loyalty program Nexa Mart launched in July 2024 in its five pilot cities (see
`cities.is_loyalty_pilot`). One row per member.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `membership_id` | integer | 🔑 Membership ID |
| 2 | `customer_id` | integer | FK → `customers`. The member |
| 3 | `join_date` | date | The day the customer joined Nexa Rewards |
| 4 | `tier` | text | Membership tier: Silver or Gold |
| 5 | `enrollment_channel` | text | Where the customer joined: In-store, Website or App |

## Sales

### orders

Every purchase: in a store, on the website or in the app. One row per order.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `order_id` | integer | 🔑 Order ID |
| 2 | `customer_id` | integer | FK → `customers`. The customer who placed the order |
| 3 | `order_ts` | date and time | When the order was placed |
| 4 | `channel` | text | Where the order was placed: In-store, Website or App |
| 5 | `store_id` | integer | FK → `stores`. The store, for in-store orders. Empty for website and app orders |
| 6 | `items_count` | integer | Number of product lines in the order, one per row in `order_items`. A line can have a quantity above 1 |
| 7 | `gross_amount` | decimal | Order value before discounts, in US dollars |
| 8 | `discount_amount` | decimal | Total discount on the order, in US dollars: `gross_amount` minus `net_amount` |
| 9 | `net_amount` | decimal | Order value after discounts, in US dollars: what the customer paid |
| 10 | `payment_method` | text | How the customer paid: Card, Cash, Digital wallet or Buy now pay later |

### order_items

The products in each order. One row per product line in an order.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `order_item_id` | integer | 🔑 Order line ID |
| 2 | `order_id` | integer | FK → `orders`. The order this line belongs to |
| 3 | `product_id` | integer | FK → `products`. The product bought |
| 4 | `quantity` | integer | Number of units of the product on this line |
| 5 | `unit_price` | decimal | Price per unit on this line, before the line's discount, in US dollars |
| 6 | `discount_pct` | decimal | The line's discount as a fraction: 0.12 means 12% off, 0 means no discount |
| 7 | `line_total` | decimal | What the customer paid for this line after the discount, in US dollars |

### returns

Order lines that customers brought or sent back. One row per returned line.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `return_id` | integer | 🔑 Return ID |
| 2 | `order_item_id` | integer | FK → `order_items`. The returned line |
| 3 | `order_id` | integer | FK → `orders`. The order the line belongs to |
| 4 | `return_ts` | date and time | When the return was processed |
| 5 | `return_channel` | text | In-store (returned at a store) or Online (handled by online customer service) |
| 6 | `store_id` | integer | FK → `stores`. The store that took the return. Empty for online returns |
| 7 | `reason` | text | Why the customer returned it: Changed mind, Damaged item, Not as described, Wrong size, Defective or Expired/defective |
| 8 | `refund_amount` | decimal | Amount refunded to the customer, in US dollars |
| 9 | `processed_by_staff_id` | integer | FK → `staff`. The staff member who processed the return |

## Service

### deliveries

Every website and app order is shipped to the customer's home by a delivery company. One row per online order.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `delivery_id` | integer | 🔑 Delivery ID |
| 2 | `order_id` | integer | FK → `orders`. The online order |
| 3 | `carrier` | text | Delivery company: SwiftShip, ParcelPro or RoadRunner Logistics |
| 4 | `promised_days` | integer | The delivery promise shown at checkout, in days from the order |
| 5 | `dispatched_ts` | date and time | When the parcel left Nexa Mart's fulfillment center |
| 6 | `delivered_ts` | date and time | When the parcel was delivered. Empty while it is in transit |
| 7 | `delivery_status` | text | Delivered or In transit, on 31 December 2025 |
| 8 | `is_delayed` | true/false | `true` if the parcel arrived more than `promised_days` days after the order was placed. Empty while it is in transit |

### complaints

Customer complaints, each about one order. One row per complaint.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `complaint_id` | integer | 🔑 Complaint ID |
| 2 | `order_id` | integer | FK → `orders`. The order the complaint is about |
| 3 | `customer_id` | integer | FK → `customers`. The customer who complained |
| 4 | `created_ts` | date and time | When the complaint was made |
| 5 | `category` | text | What it was about: Late delivery, Damaged item, Wrong item, Refund issue, Website/App issue, Staff behavior, Product quality or Billing error |
| 6 | `contact_channel` | text | How the customer complained: In-store, Phone, Email or App chat |
| 7 | `is_resolved` | true/false | `true` if the complaint was resolved by 31 December 2025 |
| 8 | `resolved_ts` | date and time | When the complaint was resolved. Empty if it wasn't |

## Risk

### fraud_checks

Nexa Mart's fraud system started on 1 October 2025 and checks every online order from that day on. One row per
checked order.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `check_id` | integer | 🔑 Check ID |
| 2 | `order_id` | integer | FK → `orders`. The online order checked |
| 3 | `check_ts` | date and time | When the check ran, within a minute of the order |
| 4 | `risk_score` | decimal | The system's fraud risk score, from 0 (lowest risk) to 100 (highest) |
| 5 | `flagged` | true/false | `true` if the system flagged the order as possible fraud |
| 6 | `confirmed_fraud` | true/false | `true` if the order was confirmed as fraud |

## Marketing

### campaigns

Nexa Mart's marketing campaigns. One row per campaign.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `campaign_id` | integer | 🔑 Campaign ID |
| 2 | `campaign_name` | text | Campaign name, for example "Festive Mega Sale 2024" |
| 3 | `start_date` | date | The campaign's first day |
| 4 | `end_date` | date | The campaign's last day (included) |
| 5 | `channel` | text | Media used: Digital, TV & Digital or Multi-channel |
| 6 | `budget_usd` | integer | Campaign budget, in US dollars |
| 7 | `objective` | text | What the campaign aimed at, for example Sales |

### campaign_regions

Which regions each campaign ran in: the link between `campaigns` and `regions`. One row per campaign per region.
The key is the pair `campaign_id` + `region_id`.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `campaign_id` | integer | 🔑 FK → `campaigns` |
| 2 | `region_id` | integer | 🔑 FK → `regions` |

### survey_invitations

In June 2025, Nexa Mart invited 10,000 customers to a customer satisfaction survey. One row per invited customer.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `invitation_id` | integer | 🔑 Invitation ID |
| 2 | `customer_id` | integer | FK → `customers`. The invited customer |
| 3 | `invited_date` | date | The day the invitation was sent |
| 4 | `invite_channel` | text | How the invitation was sent: Email or App push |
| 5 | `responded` | true/false | `true` if the customer completed the survey (their answers are in `survey_responses`) |

### survey_responses

The completed surveys. One row per response.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `response_id` | integer | 🔑 Response ID |
| 2 | `invitation_id` | integer | FK → `survey_invitations`. The invitation answered |
| 3 | `customer_id` | integer | FK → `customers`. The customer who answered |
| 4 | `response_date` | date | The day the customer answered |
| 5 | `csat_score` | integer | Customer satisfaction, from 1 (very dissatisfied) to 5 (very satisfied) |
| 6 | `nps_score` | integer | How likely the customer is to recommend Nexa Mart, from 0 (not at all likely) to 10 (extremely likely). The basis of the Net Promoter Score |

## Digital

### experiments

The A/B tests Nexa Mart ran on its website and app. One row per experiment.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `experiment_id` | text | 🔑 Experiment ID: EXP-001, EXP-002 or EXP-003 |
| 2 | `experiment_name` | text | What was tested |
| 3 | `start_date` | date | The experiment's first day |
| 4 | `end_date` | date | The experiment's last day (included) |
| 5 | `population` | text | Which sessions took part |
| 6 | `primary_metric` | text | The main outcome the experiment measures |
| 7 | `variant_a` | text | What sessions in variant A saw: the current experience |
| 8 | `variant_b` | text | What sessions in variant B saw: the new experience |

### experiment_sessions

The website and app sessions in each experiment. One row per session.

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `session_id` | integer | 🔑 Session ID |
| 2 | `experiment_id` | text | FK → `experiments`. The experiment the session took part in |
| 3 | `session_start_ts` | date and time | When the session started |
| 4 | `customer_id` | integer | FK → `customers`. The returning customer. Empty for new visitors |
| 5 | `visitor_type` | text | New or Returning |
| 6 | `platform` | text | App or Website |
| 7 | `app_version` | text | The app version, for example 5.3, for app sessions where it was logged. Empty for website sessions and when it wasn't logged |
| 8 | `variant` | text | The version the session was assigned to at random: A (`variant_a`) or B (`variant_b`) |
| 9 | `prior_90d_orders` | integer | Orders the visitor placed in the 90 days before the session. 0 for new visitors |
| 10 | `converted` | true/false | `true` if the session reached the experiment's primary metric: completed checkout (EXP-001), placed an order (EXP-002) or added gift wrap (EXP-003) |
| 11 | `revenue_usd` | decimal | Revenue from the session, in US dollars. 0 if the session didn't convert |

---

<sub>Coral Petal AI™ Academy · Statistics for Data Science: Nexa Mart · Nexa Mart and its data are fictional,
generated for this program.</sub>
