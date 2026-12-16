# -*- coding: utf-8 -*-
"""Articles 02 to 08."""

FCAC = "https://www.canada.ca/en/financial-consumer-agency/services/"

ARTICLES_A = [
{
 "num": "02",
 "slug": "credit-card-interest",
 "title": "How credit card interest is charged",
 "short": "One card, three rates, and a clock that starts at the purchase, not the due date.",
 "meta": "A Canadian credit card charges no interest on purchases you clear in full. Leave part of the balance and interest runs from the purchase date, at rates that differ by transaction type.",
 "body": """
  <header class="head">
    <p class="eyebrow">Every rule, explained: 02</p>
    <h1>How credit card interest is charged</h1>
    <p class="intro">A credit card charges nothing on purchases you clear in full by the due date. Leave any part of the balance, and interest is worked out from the day each purchase was posted, at a rate that depends on what the transaction was.</p>
  </header>

  <section class="sec">
    <p class="label">The switch</p>
    <h2>Full balance, or the purchase date</h2>

    <p>The statement gives you a due date. Pay the whole balance by then and the purchases on it cost you nothing extra. Pay less than the whole balance and the clock does not start at the due date. It goes back to the day the purchase was posted to your account.</p>

    <blockquote class="key">
      <p>If you don't pay your balance by the due date, you'll pay interest from the date you made the purchase.</p>
      <footer>Financial Consumer Agency of Canada, <a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/pay-off-credit-card.html">Paying off your credit card</a></footer>
    </blockquote>

    <p>So a $900 purchase posted on 16 January can carry interest for every day between 16 January and the day the balance finally reaches zero, even if the statement only arrives on 31 January.</p>
  </section>

  <section class="sec">
    <p class="label">The rates</p>
    <h2>One card, three prices</h2>

    <p>The rate on your card is not one number. It is set by your agreement, and it changes with the kind of transaction you made.</p>

    <table class="table">
      <caption>What a transaction can cost, by type</caption>
      <thead>
        <tr><th>Transaction</th><th>Rate in the regulator's example</th><th>When interest starts</th></tr>
      </thead>
      <tbody>
        <tr><td>Purchase</td><td>19%</td><td>Only if the balance is not cleared by the due date, then counted back to the purchase date</td></tr>
        <tr><td>Cash advance</td><td>22%</td><td>The day you take the money</td></tr>
        <tr><td>Balance transfer</td><td>Promotional rate, then the card's rate</td><td>The day of the transfer</td></tr>
      </tbody>
    </table>
    <p class="table-note">The 19% and 22% are the figures the Financial Consumer Agency of Canada uses to show that rates differ by transaction type. Your agreement sets your own rates, and specialized or retail cards can be higher.</p>

    <p>That difference is why the same $1,000 can cost two different amounts on the same card in the same month. A purchase carried for a week costs less than a cash advance carried for the same week.</p>
  </section>

  <section class="sec">
    <p class="label">The average</p>
    <h2>What cards charge across the country</h2>

    <p>The Bank of Canada publishes a monthly series for credit card lending. In October 2026 it stood at 21.26% a year.</p>

    <p>At that rate, a balance of $800 carried for 30 days costs:</p>

    <ol class="steps">
      <li><span class="step-n">1</span><p>One day of interest: $800 &times; 21.26% &divide; 365 = <strong>$0.4660</strong>.</p></li>
      <li><span class="step-n">2</span><p>Thirty days: $0.4660 &times; 30 = <strong>$13.98</strong>.</p></li>
      <li><span class="step-n">3</span><p>Carried for a year without a payment, the same balance would cost about <strong>$170</strong> in interest.</p></li>
    </ol>

    <p class="rate">The rate behind it: Bank of Canada series <strong>V122667812</strong>, credit card loans, <strong>October 2026: 21.26%</strong>, read on 16 December 2026. <a href="https://www.bankofcanada.ca/valet/observations/V122667812/json">The series</a> is published monthly and the figure moves.</p>
  </section>

  <section class="sec">
    <p class="label">The order</p>
    <h2>Which part of the balance your payment hits</h2>

    <p>When your balance is made of parts charged at different rates, the order of payments decides how much interest you save. For a federally regulated issuer, the minimum payment usually goes to the part of the balance with the lowest rate. Anything above the minimum goes either to the highest-rate part or across the whole balance in proportion, depending on the issuer.</p>

    <p>Read your agreement for which method your issuer uses. It changes the answer to a simple question: if I pay $200 extra this month, which balance does it reduce?</p>
  </section>

  <section class="sec">
    <p class="label">On the statement</p>
    <h2>What the issuer has to show you</h2>

    <p>If your card comes from a federally regulated institution, the statement must show the interest rates that apply to your balance. It must also show how long it would take to clear the balance by paying only the minimum. That second figure is often the most useful number on the page.</p>

    <div class="callout">
      <p class="callout-title">What a card costs the merchant</p>
      <p>A merchant may add a surcharge for paying by credit card, except in Quebec. The Financial Consumer Agency of Canada puts the maximum at about 2.4% of the purchase. The merchant must tell you before the payment goes through, at the till and on the receipt, so you can pay another way or walk away.</p>
      <footer>Financial Consumer Agency of Canada, <a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html">How credit cards work</a></footer>
    </div>
  </section>
""",
 "sources": """      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/pay-off-credit-card.html">Financial Consumer Agency of Canada, Paying off your credit card</a>: interest runs from the date of the purchase when the balance is not paid in full, and the rules on how payments are applied.</li>
      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html">Financial Consumer Agency of Canada, How credit cards work</a>: the 19% purchase and 22% cash advance example, the different rates by transaction type, the statement requirements, and the merchant surcharge of up to 2.4%.</li>
      <li><a href="https://www.bankofcanada.ca/valet/observations/V122667812/json">Bank of Canada, series V122667812</a>: credit card loans, 21.26% for October 2026.</li>""",
 "closing": """    <p><strong>What this decides.</strong> Whether a purchase costs anything beyond its price, and from which date the interest is counted. Clearing the statement balance by the due date keeps a purchase free of interest; anything less starts the count at the purchase date.</p>
    <p><strong>What it does not decide.</strong> Your rate, which is in your agreement and can change with notice, and the rate on cash advances, balance transfers and cash-like transactions, which are usually higher and have no interest-free window at all.</p>"""
},
{
 "num": "03",
 "slug": "minimum-payment",
 "title": "The minimum payment",
 "short": "What $60 a month does to a $2,000 balance, and what $160 does instead.",
 "meta": "The minimum payment on a Canadian credit card is usually $10 or about 3% of the balance. The regulator's own table shows what paying only that costs: $793 in interest on a $2,000 balance.",
 "body": """
  <header class="head">
    <p class="eyebrow">Every rule, explained: 03</p>
    <h1>The minimum payment</h1>
    <p class="intro">The minimum is the smallest payment that keeps the account in good standing. It is not a plan to pay the balance off. On a $2,000 balance at 18%, paying the minimum takes 3 years and 11 months and adds $793 in interest.</p>
  </header>

  <section class="sec">
    <p class="label">The formula</p>
    <h2>Two ways issuers set it</h2>

    <p>Your agreement uses one of two methods, and it has to say which:</p>

    <ul class="plain">
      <li>A flat dollar amount, usually <strong>$10</strong>, plus any interest and fees charged that month.</li>
      <li>The higher of a dollar amount, typically <strong>$10</strong>, or a percentage of your outstanding balance, typically <strong>3%</strong>.</li>
    </ul>

    <p>Quebec sets its own floor: since 1 August 2025, the minimum payment for Quebec residents is <strong>5%</strong> of the balance.</p>

    <blockquote class="key">
      <p>Your credit agreement will tell you which method your credit card issuer uses to calculate your minimum payment.</p>
      <footer>Financial Consumer Agency of Canada, <a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/pay-off-credit-card.html">Paying off your credit card</a></footer>
    </blockquote>
  </section>

  <section class="sec">
    <p class="label">The arithmetic</p>
    <h2>Same $2,000, two payments</h2>

    <table class="table">
      <caption>A $2,000 balance at 18%, from the regulator's example</caption>
      <thead>
        <tr><th>What you pay</th><th class="num">Each month</th><th class="num">Time to clear</th><th class="num">Interest paid</th><th class="num">Total paid</th></tr>
      </thead>
      <tbody>
        <tr><td>Only the minimum</td><td class="num">$60</td><td class="num">3 years, 11 months</td><td class="num">$793</td><td class="num">$2,793</td></tr>
        <tr><td>Minimum plus $100</td><td class="num">$160</td><td class="num">1 year, 2 months</td><td class="num">$231</td><td class="num">$2,231</td></tr>
      </tbody>
    </table>
    <p class="table-note">Source: Financial Consumer Agency of Canada, Paying off your credit card. The interest saved by paying $100 more a month is $562, and the debt ends 33 months sooner.</p>

    <p>The minimum is built to shrink as the balance shrinks. On the 3% method, the payment falls with the balance, so the last stretch of the debt is paid at the slowest rate. That is why the first years of minimum payments move the balance so little.</p>
  </section>

  <section class="sec">
    <p class="label">On the statement</p>
    <h2>The number the issuer must print</h2>

    <p>If your issuer is federally regulated, your statement has to show how long it would take to pay off the balance by making only the minimum payment. It is a plain estimate, and it is the clearest measure of what the minimum buys.</p>

    <p>If your balance sits at the limit and the minimum only covers the interest, the statement's estimate will show a term measured in decades. In that case the payment is not reducing the debt at all.</p>
  </section>

  <section class="sec">
    <p class="label">If you miss it</p>
    <h2>What a late minimum costs</h2>

    <p>Missing the minimum, or paying after the due date, can do four things at once:</p>

    <ul class="plain">
      <li>raise your interest rate, sometimes only for a while, sometimes permanently;</li>
      <li>end a promotional rate you were relying on;</li>
      <li>put a late payment on your credit report, which stays there and affects your score;</li>
      <li>in the worst case, lead the issuer to cancel the card.</li>
    </ul>

    <p>If the due date falls on a weekend or a holiday, a payment made on the next business day counts as on time. The issuer has to tell you before an interest rate increase takes effect.</p>
  </section>
""",
 "sources": """      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/pay-off-credit-card.html">Financial Consumer Agency of Canada, Paying off your credit card</a>: the two minimum payment methods, the 5% Quebec minimum from 1 August 2025, the $2,000 comparison table, the statement requirement, and the consequences of a late payment.</li>
      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html">Financial Consumer Agency of Canada, How credit cards work</a>: notice before an interest rate increase, and the effect of missing payments on a promotional rate.</li>""",
 "closing": """    <p><strong>What the minimum does.</strong> It keeps the account in good standing and protects your credit file. It is a floor, not a schedule: the issuer must show you how long paying only that floor would take.</p>
    <p><strong>What it does not do.</strong> It does not stop interest, and on the percentage method it falls as the balance falls, which lengthens the repayment. Any amount above the minimum goes to the balance itself.</p>"""
},
{
 "num": "04",
 "slug": "cash-advances",
 "title": "Cash advances",
 "short": "No grace period, a higher rate, a fee, and the clock starts the same day.",
 "meta": "A cash advance on a Canadian credit card has no interest-free period. Interest starts the day you take the money, at a rate usually above the purchase rate, plus a fee.",
 "body": """
  <header class="head">
    <p class="eyebrow">Every rule, explained: 04</p>
    <h1>Cash advances</h1>
    <p class="intro">A cash advance is the one credit card transaction with no interest-free window. The rate is usually higher than the purchase rate, a fee is usually charged, and interest starts on the day you take the money.</p>
  </header>

  <section class="sec">
    <p class="label">The rule</p>
    <h2>There is no grace period</h2>

    <blockquote class="key">
      <p>There is no interest-free grace period with cash advances. You'll pay interest from the date you get a cash advance until you pay it back in full.</p>
      <footer>Financial Consumer Agency of Canada, <a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html">How credit cards work</a></footer>
    </blockquote>

    <p>The 21-day window that protects purchases does not reach this transaction. Withdraw $200 from an ATM on a card and interest starts that day, whether or not you clear the statement in full later.</p>

    <p>The rate is usually higher as well. In the regulator's example, purchases sit at 19% and cash advances at 22%. Your agreement sets both numbers.</p>
  </section>

  <section class="sec">
    <p class="label">The fee</p>
    <h2>What the withdrawal itself costs</h2>

    <p>On top of interest, most issuers charge a fee each time you take a cash advance. It can be:</p>

    <ul class="plain">
      <li>a fixed amount per advance;</li>
      <li>a percentage of the amount advanced;</li>
      <li>a fixed amount plus a percentage.</li>
    </ul>

    <p>Some issuers set a minimum and a maximum for that fee, which matters most on small withdrawals: a $5 minimum on a $40 advance is 12.5% before any interest is counted.</p>
  </section>

  <section class="sec">
    <p class="label">The wider net</p>
    <h2>Transactions treated as cash</h2>

    <p>Issuers often apply the cash advance rules to transactions that are not cash in your hand:</p>

    <ul class="plain">
      <li>wire transfers between financial institutions;</li>
      <li>money orders;</li>
      <li>travellers' cheques;</li>
      <li>gaming transactions, such as casino chips and lottery tickets;</li>
      <li>credit card cheques, the paper cheques some issuers mail out.</li>
    </ul>

    <p>These are charged from the day of the transaction, at the cash rate, often with the same fee. If you do not want credit card cheques, cut them up and ask the issuer to stop sending them.</p>
  </section>

  <section class="sec">
    <p class="label">The comparison</p>
    <h2>$300 for 14 days, four ways</h2>

    <table class="table">
      <caption>What $300 costs over 14 days, by borrowing method</caption>
      <thead>
        <tr><th>Method</th><th class="num">Cost</th></tr>
      </thead>
      <tbody>
        <tr><td>Line of credit, $5 administration fee, 8% a year</td><td class="num">$5.92</td></tr>
        <tr><td>Overdraft protection, $5 fee, 21% a year</td><td class="num">$7.42</td></tr>
        <tr><td>Credit card cash advance, $5 fee, 23% a year</td><td class="num">$7.65</td></tr>
        <tr><td>Payday loan at $14 per $100</td><td class="num">$42.00</td></tr>
      </tbody>
    </table>
    <p class="table-note">Source: Financial Consumer Agency of Canada, Payday loans. The figures are illustrative, and the assumptions are printed with the table on that page.</p>

    <p>A cash advance is not the cheapest way to borrow, but it is not the most expensive either. The point of the table is the gap between the first three rows and the last one.</p>
  </section>
""",
 "sources": """      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html">Financial Consumer Agency of Canada, How credit cards work</a>: no grace period on cash advances, the higher rate, the fee structures, the list of cash-like transactions and credit card cheques.</li>
      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/loans/payday-loans.html">Financial Consumer Agency of Canada, Payday loans</a>: the $300 for 14 days comparison, including the $7.65 cash advance cost.</li>""",
 "closing": """    <p><strong>What this rule does.</strong> It puts a cash advance outside the interest-free window entirely. Interest runs from the day of the withdrawal to the day it is repaid, and a fee usually applies on top.</p>
    <p><strong>What it does not do.</strong> It does not make the advance part of your purchase balance for interest purposes, and it does not stop the minimum payment from being applied to the cheapest part of your balance first. A cash advance left unpaid is the most expensive thing on most statements.</p>"""
},
{
 "num": "05",
 "slug": "balance-transfers",
 "title": "Balance transfers",
 "short": "A fee of 2% to 5%, a promotional rate with an end date, and no grace period.",
 "meta": "A balance transfer moves a card balance to another card, usually for a fee of 2% to 5% and a promotional rate that expires. Interest starts the day of the transfer.",
 "body": """
  <header class="head">
    <p class="eyebrow">Every rule, explained: 05</p>
    <h1>Balance transfers</h1>
    <p class="intro">A balance transfer moves what you owe on one card to another card, usually at a lower promotional rate and usually for a fee. The rate has an end date, the fee is charged at the start, and the transferred balance never gets an interest-free window.</p>
  </header>

  <section class="sec">
    <p class="label">The fee</p>
    <h2>Charged before you save anything</h2>

    <p>The transfer fee is usually a percentage of the amount moved. The Financial Consumer Agency of Canada uses 3% in its example: transfer $1,000 and the fee is $30, added to the new card's balance.</p>

    <p>The Ombudsman for Banking Services and Investments, which handles complaints about banks, puts the usual range at <strong>2% to 5%</strong> of the transferred balance, billed on top of interest.</p>

    <div class="callout">
      <p class="callout-title">The break-even question</p>
      <p>A 3% fee on $5,000 is $150. If the promotional rate saves you $60 a month in interest, the fee is covered in two and a half months. If it saves you $15 a month, it takes ten. The fee is certain; the saving depends on how long the promotion lasts and how much you pay down.</p>
    </div>
  </section>

  <section class="sec">
    <p class="label">The interest</p>
    <h2>From the day of the transfer</h2>

    <p>The 21-day grace period applies to purchases. It does not apply to a balance transfer. Interest on the transferred amount starts the day the transfer is made and runs until that amount is repaid.</p>

    <blockquote class="key">
      <p>Credit card companies charge interest from the time a balance is transferred until the balance is repaid, with no grace period. Lower promotional interest rates are typically offered for this balance until the end of the promotional period.</p>
      <footer>Ombudsman for Banking Services and Investments, <a href="https://www.obsi.ca/en/news/posts/consumer-bulletin-things-to-consider-before-you-accept-a-balance-transfer-offer/">Consumer bulletin on balance transfer offers</a>, February 2025</footer>
    </blockquote>

    <p>When the promotional period ends, the remaining balance moves to the card's standard rate, which is usually much higher. The promotion is a window, not a new rate.</p>
  </section>

  <section class="sec">
    <p class="label">The order of payments</p>
    <h2>New purchases can be the expensive part</h2>

    <p>On a card carrying a transferred balance, payments are usually applied to the transferred amount first. New purchases sit behind it, charged at the standard rate, until the transfer is cleared. That can turn a 0% promotion into an expensive card for everyday spending.</p>

    <p>The ombudsman's advice follows from that: do not put new charges on the card during the promotional period, and read the agreement for how payments are allocated.</p>

    <p>Two other terms are worth checking in the offer: most promotions can be withdrawn if you miss a payment or go over your limit, and many offers require you to open a new card, which means a credit check and a new account on your credit report.</p>
  </section>

  <section class="sec">
    <p class="label">The alternative</p>
    <h2>When a transfer is the wrong tool</h2>

    <p>A balance transfer is built to move a debt you can clear inside the promotional window. If the balance will still be there when the promotion ends, the comparison is with a line of credit or a personal loan, which usually carry a lower rate than a card and a balance that falls with every payment.</p>
  </section>
""",
 "sources": """      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-cards/credit-card-work.html">Financial Consumer Agency of Canada, How credit cards work</a>: what a balance transfer is, the 3% fee on a $1,000 transfer, the promotional period, and the rule that the grace period does not apply to balance transfers.</li>
      <li><a href="https://www.obsi.ca/en/news/posts/consumer-bulletin-things-to-consider-before-you-accept-a-balance-transfer-offer/">Ombudsman for Banking Services and Investments, Consumer bulletin: things to consider before you accept a balance transfer offer</a> (February 2025): the 2% to 5% fee range, interest from the date of transfer, how payments are allocated, and the risk to the promotional rate.</li>""",
 "closing": """    <p><strong>What a transfer does.</strong> It moves a balance to a lower rate for a set period, for a fee charged up front. Interest starts on the day of the transfer, and the promotional rate ends on a fixed date.</p>
    <p><strong>What it does not do.</strong> It does not remove the debt, extend the 21-day grace period to the transferred amount, or protect the promotional rate if a payment is missed. Whether it saves money depends on the fee, the length of the promotion and how much of the balance is cleared before it ends.</p>"""
},
{
 "num": "06",
 "slug": "unauthorized-transactions",
 "title": "A charge that isn't yours",
 "short": "The $50 legal limit on credit card liability, and the 30 days that matter on a bank account.",
 "meta": "On a Canadian credit card your maximum liability for an unauthorized transaction is $50 by law, unless there was gross negligence. On a deposit account you usually have 30 days from the statement to dispute.",
 "body": """
  <header class="head">
    <p class="eyebrow">Every rule, explained: 06</p>
    <h1>A charge that isn't yours</h1>
    <p class="intro">When a card is used without your permission, the law puts a ceiling on what you can be asked to pay: $50 on a credit card. The ceiling holds unless the issuer can show gross negligence, and the clock on reporting starts at the statement.</p>
  </header>

  <section class="sec">
    <p class="label">The ceiling</p>
    <h2>$50, by law</h2>

    <blockquote class="key">
      <p>When an unauthorized transaction is made with your credit card, your maximum liability, by law, can't be more than $50.00 unless you demonstrated gross negligence.</p>
      <footer>Financial Consumer Agency of Canada, <a href="https://www.canada.ca/en/financial-consumer-agency/services/resolving-unauthorized-transaction.html">Resolving an unauthorized transaction</a></footer>
    </blockquote>

    <p>In practice the ceiling is rarely reached. Visa, Mastercard, American Express and Interac have each committed to protect cardholders against loss from unauthorized use, which means the card networks themselves promise not to hold you responsible.</p>

    <p>The legal limit applies to credit cards. For a debit card or a bank account, the outcome depends on whether you took reasonable steps to protect your PIN, and on how quickly you reported the problem.</p>
  </section>

  <section class="sec">
    <p class="label">The deadlines</p>
    <h2>Thirty days, usually</h2>

    <p>For deposit accounts, such as chequing and savings accounts, you usually have <strong>30 days</strong> from the date of the statement to dispute a transaction. Card agreements can set their own deadlines, so the reporting window in your agreement is the one that counts.</p>

    <p>Report late and the issuer may treat the transaction as yours. Report on time and a federally regulated institution must investigate, taking all relevant factors into account before deciding who pays.</p>
  </section>

  <section class="sec">
    <p class="label">The debit side</p>
    <h2>What can make you liable</h2>

    <p>Debit card protection covers purchases in store, at a terminal, at an ATM and online. It depends on the PIN being protected. The regulator lists the situations where a cardholder can be held responsible:</p>

    <ul class="plain">
      <li>using a date of birth or telephone number as a PIN;</li>
      <li>sharing the PIN with anyone, including family;</li>
      <li>keeping a written record of the PIN near the card, or writing it on the card;</li>
      <li>not reporting a lost or stolen card within the time the agreement sets;</li>
      <li>refusing to cooperate with an investigation;</li>
      <li>making fraudulent deposits with the card.</li>
    </ul>

    <p>Losses from technical failures, from being forced to use a card, and from a PIN observed over your shoulder are not yours to carry, provided you took the steps above.</p>
  </section>

  <section class="sec">
    <p class="label">The first hour</p>
    <h2>What to do, in order</h2>

    <ol class="steps">
      <li><span class="step-n">1</span><p>Change your passwords and PINs.</p></li>
      <li><span class="step-n">2</span><p>Call the issuer or the bank and report the transactions you did not make or approve.</p></li>
      <li><span class="step-n">3</span><p>Check your credit report for credit you did not apply for.</p></li>
      <li><span class="step-n">4</span><p>Keep watching the account after the report, in case a second charge follows.</p></li>
    </ol>

    <p>Write down the date you reported it and the name of whoever took the call. If the issuer finds against you, its complaint procedure has to include an outside body you can escalate to.</p>
  </section>
""",
 "sources": """      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/resolving-unauthorized-transaction.html">Financial Consumer Agency of Canada, Resolving an unauthorized transaction</a>: the $50 legal maximum, the 30-day dispute window on deposit accounts, the duty to investigate, and the list of situations where a debit cardholder can be liable.</li>
      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/banking/using-debit.html">Financial Consumer Agency of Canada, Using debit cards</a>: debit card protections, PIN responsibilities and the card network commitments.</li>""",
 "closing": """    <p><strong>What the rule does.</strong> It caps what a credit cardholder can be asked to pay for an unauthorized transaction at $50, unless gross negligence is shown, and it requires a federally regulated issuer to investigate a report.</p>
    <p><strong>What it does not do.</strong> It does not remove the reporting deadline in your agreement, and it does not cover a PIN you shared or wrote down. On a bank account the protection is built on how carefully the card and PIN were kept.</p>"""
},
{
 "num": "07",
 "slug": "credit-report-and-score",
 "title": "Your credit report and score",
 "short": "Two bureaus, a score between 300 and 900, and how to get both for free.",
 "meta": "Canada has two credit bureaus, Equifax and TransUnion, and scores usually run from 300 to 900. You can get your report free from both, and your score free from Equifax in every province.",
 "body": """
  <header class="head">
    <p class="eyebrow">Every rule, explained: 07</p>
    <h1>Your credit report and score</h1>
    <p class="intro">Two private companies hold the record of how you borrow in Canada. The report is the history; the score is a number between 300 and 900 built from it. Both are free to see, and checking your own does not affect the score.</p>
  </header>

  <section class="sec">
    <p class="label">The two bureaus</p>
    <h2>Equifax and TransUnion</h2>

    <p>Canada has two main credit bureaus. They collect information from lenders, update it at least once a month, and sell access to lenders, landlords, insurers and employers who are allowed to see it. They only collect information about your credit activity in Canada.</p>

    <p>Because the two hold separate files, an error can sit on one and not the other. Checking both is the only way to see what a given lender might see.</p>
  </section>

  <section class="sec">
    <p class="label">The file</p>
    <h2>What is on the report</h2>

    <ul class="plain">
      <li>Your name, date of birth, current and previous addresses, telephone numbers, social insurance number, driver's licence number, passport number, and current and previous employers.</li>
      <li>Every credit account: cards, loans, lines of credit, retail cards, and often phone, internet and utility accounts.</li>
      <li>How much you owe on each, whether payments are on time, whether you have gone over the limit, and whether an account went to collections.</li>
      <li>Non-sufficient funds payments and bad cheques, bankruptcies, court decisions, registered liens.</li>
      <li>Inquiries from lenders who requested your report in the last <strong>3 years</strong>.</li>
    </ul>
  </section>

  <section class="sec">
    <p class="label">The number</p>
    <h2>300 to 900</h2>

    <p>Scores usually run from 300 to 900, and a higher number is better. The bureaus do not publish their formulas, but the factors are known: how long you have had credit, the types of credit you use, whether you carry a balance, how close you are to your limits, how often you apply for new credit, and whether anything went to collections or insolvency.</p>

    <p>A useful way to read it: a $5,000 limit with $4,500 owing looks riskier than the same limit with $1,000 owing. The ratio matters more than the dollar figure.</p>

    <p>The score you see may not be the score a lender sees, because a lender can weight the same information differently. Checking your own report or score does not affect it; a lender's check creates an inquiry.</p>
  </section>

  <section class="sec">
    <p class="label">Free access</p>
    <h2>Getting the report and the score</h2>

    <table class="table">
      <caption>Free from the two bureaus</caption>
      <thead>
        <tr><th>What</th><th>Equifax</th><th>TransUnion</th></tr>
      </thead>
      <tbody>
        <tr><td>Credit report online</td><td>Free</td><td>Free, as a Consumer Disclosure</td></tr>
        <tr><td>Credit score online</td><td>Free in all provinces and territories</td><td>Free in Quebec and Ontario</td></tr>
        <tr><td>By mail</td><td>Free, with a form and copies of 2 pieces of ID</td><td>Free, same process</td></tr>
        <tr><td>By phone</td><td>1-800-465-7166</td><td>1-800-663-9980</td></tr>
      </tbody>
    </table>
    <p class="table-note">Source: Financial Consumer Agency of Canada, Getting your credit report and credit score, read 16 December 2026.</p>

    <p>Some banks also show a free score in their banking app. Companies that offer a free score in exchange for a sign-up are selling something else; read what they do with the data before you hand it over.</p>
  </section>

  <section class="sec">
    <p class="label">Consent</p>
    <h2>Who can look, and when</h2>

    <p>In most provinces you must consent before a business checks your credit. Signing a credit application gives that consent, and it usually lasts as long as the account stays open. Nova Scotia, Prince Edward Island and Saskatchewan only require the business to tell you it is checking.</p>

    <p>Governments, courts and police can see a report in specific circumstances set by law. Everything else follows the consent rule, which is why a landlord or a phone company asking to check your credit is asking for something you can refuse, at the cost of the account.</p>
  </section>
""",
 "sources": """      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-reports-score/credit-report-score-basics.html">Financial Consumer Agency of Canada, Credit report and score basics</a>: what the report contains, the 300 to 900 range, the factors behind the score, the two bureaus, and the consent rules.</li>
      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-reports-score/order-credit-report.html">Financial Consumer Agency of Canada, Getting your credit report and credit score</a>: free reports online and by mail, free scores by province, and the bureau phone numbers.</li>
      <li><a href="https://www.transunion.ca/consumer/consumer-disclosure">TransUnion Canada, Consumer Disclosure</a> and <a href="https://www.equifax.ca/personal/products/equifax-consumer-credit-report/">Equifax Canada, Consumer Credit Report</a>: the bureaus' own free-report pages.</li>""",
 "closing": """    <p><strong>What the report does.</strong> It records how you have used credit, and it decides whether a lender offers you credit, at what rate, and how large a limit. It can also affect a rental application or a job.</p>
    <p><strong>What it does not do.</strong> It does not contain your income, your bank balances or your spending, and checking it yourself leaves no mark. A score is one lender's reading of the file, not a fixed grade.</p>"""
},
{
 "num": "08",
 "slug": "credit-report-errors",
 "title": "An error on your credit report",
 "short": "The bureau has to correct a proven error for free. Here is the route, in order.",
 "meta": "You have the right to dispute anything on your Canadian credit report you believe is wrong, and the bureau must correct a proven error for free. A consumer statement costs nothing either.",
 "body": """
  <header class="head">
    <p class="eyebrow">Every rule, explained: 08</p>
    <h1>An error on your credit report</h1>
    <p class="intro">A wrong address is harmless. A payment marked late when you paid on time is not: it can raise the rate on your next loan. You have the right to dispute it, and the bureau has to correct an error it confirms, at no charge.</p>
  </header>

  <section class="sec">
    <p class="label">What to look for</p>
    <h2>Five things worth checking</h2>

    <ul class="plain">
      <li>Personal details that are wrong, such as an address or a date of birth.</li>
      <li>Credit cards or loans that are not yours, which can be a sign of identity theft.</li>
      <li>A payment marked late that you made on time.</li>
      <li>An account still listed after the maximum time it is allowed to stay.</li>
      <li>A balance or a limit that does not match your statements.</li>
    </ul>

    <p>Pull both files. Equifax and TransUnion hold separate records, and a lender may use either.</p>
  </section>

  <section class="sec">
    <p class="label">The dispute</p>
    <h2>Five steps, in this order</h2>

    <ol class="steps">
      <li><span class="step-n">1</span><p>Collect the documents that prove the mistake: statements, receipts, confirmation of a payment.</p></li>
      <li><span class="step-n">2</span><p>File the dispute with both bureaus, using their own forms. They must correct a confirmed error for free.</p></li>
      <li><span class="step-n">3</span><p>Call the lender as well. A lender that corrects its own records can speed the change at the bureau.</p></li>
      <li><span class="step-n">4</span><p>If the answer is unsatisfactory, escalate inside the institution. Federally regulated lenders must have a complaint process with an outside body at the end of it.</p></li>
      <li><span class="step-n">5</span><p>Add a consumer statement. It is free, it is your own words on the file, and lenders who read the report may take it into account.</p></li>
    </ol>

    <p>The bureau investigates with the lender that reported the information. If the lender stands by it, the entry stays, which is why the documents in step one decide the outcome more often than the wording of the complaint.</p>
  </section>

  <section class="sec">
    <p class="label">Fraud</p>
    <h2>When the error is someone else's account</h2>

    <p>An account you never opened is a different problem from a mistake. The order changes:</p>

    <ul class="plain">
      <li>Tell the lender and every organization affected.</li>
      <li>Ask both bureaus to place a fraud alert, which tells lenders to confirm your identity before approving credit. Bureaus may charge a fee and may ask for identification.</li>
      <li>Report the fraud to the National Fraud Reporting System.</li>
      <li>Ask about a security freeze, available in some provinces. It locks the report so lenders cannot pull it, and it has to be lifted before you apply for credit.</li>
    </ul>
  </section>

  <section class="sec">
    <p class="label">Who regulates them</p>
    <h2>The complaint that goes sideways</h2>

    <p>The federal government does not regulate credit bureaus. If a bureau handles a dispute badly, the route is the provincial or territorial consumer affairs office, not a federal regulator. That is worth knowing before spending a week on the wrong complaint form.</p>

    <p>Credit monitoring, which alerts you to changes such as a new inquiry, is sold by the bureaus and by many lenders. It is useful after a breach or a theft, and it is not a substitute for reading the report itself once a year.</p>
  </section>
""",
 "sources": """      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-reports-score/check-errors.html">Financial Consumer Agency of Canada, Checking your credit report for errors and fraud</a>: what to look for, the dispute steps, the free correction and consumer statement, fraud alerts, security freezes, and the provincial complaint route.</li>
      <li><a href="https://www.canada.ca/en/financial-consumer-agency/services/credit-reports-score/order-credit-report.html">Financial Consumer Agency of Canada, Getting your credit report and credit score</a>: where the free reports come from.</li>""",
 "closing": """    <p><strong>What the rule gives you.</strong> A right to dispute anything on the report you believe is wrong, a free correction when the error is confirmed, and a free consumer statement when it is not.</p>
    <p><strong>What it does not give you.</strong> A guarantee. If the lender maintains that the information is accurate, the bureau keeps it, and the next step is the lender's complaint process, then the outside body at the end of it.</p>"""
},
]
