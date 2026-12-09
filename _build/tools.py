# Free online calculators: (slug, title, h1, meta description, intro html, tool html+js, related paid slug, related free slug)
T = [
("grocery-unit-price-calculator",
 "Grocery Unit Price Calculator",
 "Grocery Unit Price Calculator: Which Pack Is Cheaper?",
 "Free grocery unit price calculator. Compare up to 4 packs or stores in oz, lb, fl oz, g, kg, ml or l and see which one is really cheaper and by how much.",
 "<p>Type the price and size of up to four options. The calculator converts everything to the same unit and shows which pack is cheapest and how much more the others cost.</p>",
 """<div class="calc" id="up"><div class="row head"><span>Option</span><span>Price</span><span>Size</span><span>Unit</span></div>
<div id="uprows"></div>
<div class="out" id="upout">Enter at least two options.</div></div>
<script>
(function(){const U={g:['w',1],kg:['w',1000],oz:['w',28.3495],lb:['w',453.592],ml:['v',1],l:['v',1000],'fl oz':['v',29.5735],item:['n',1]};
const rows=document.getElementById('uprows');const names=['A','B','C','D'];
rows.innerHTML=names.map((n,i)=>`<div class="row"><span><input id="un${i}" value="Option ${n}" aria-label="Option name"></span><span><input id="up${i}" type="number" step="0.01" min="0" placeholder="3.99" aria-label="Price"></span><span><input id="us${i}" type="number" step="0.01" min="0" placeholder="16" aria-label="Size"></span><span><select id="uu${i}" aria-label="Unit">${Object.keys(U).map(k=>`<option${k==='oz'?' selected':''}>${k}</option>`).join('')}</select></span></div>`).join('');
function run(){const it=[];for(let i=0;i<4;i++){const p=+document.getElementById('up'+i).value,s=+document.getElementById('us'+i).value,u=document.getElementById('uu'+i).value;if(p>0&&s>0)it.push({n:document.getElementById('un'+i).value,t:U[u][0],per:p/(s*U[u][1]),u});}
const o=document.getElementById('upout');if(it.length<2){o.innerHTML='Enter at least two options.';return;}
const types=new Set(it.map(x=>x.t));if(types.size>1){o.innerHTML='Use the same kind of unit for every option (all weight, all volume or all items).';return;}
const t=it[0].t;const base=t==='w'?['100 g',100]:t==='v'?['100 ml',100]:['item',1];it.sort((a,b)=>a.per-b.per);const best=it[0];
o.innerHTML=`<p class="win">Cheapest: <strong>${best.n}</strong> at ${(best.per*base[1]).toFixed(3)} per ${base[0]}</p><ul>`+it.slice(1).map(x=>`<li>${x.n}: ${(x.per*base[1]).toFixed(3)} per ${base[0]}, <strong>${Math.round((x.per/best.per-1)*100)}% more</strong></li>`).join('')+'</ul>';}
document.getElementById('up').addEventListener('input',run);})();
</script>""",
 "grocery-price-book-deal-finder", "free-grocery-unit-price-calculator"),

("black-friday-countdown",
 "Black Friday Countdown & Deal Checker",
 "Black Friday 2026 Countdown and Deal Checker",
 "How many days until Black Friday, Cyber Monday and Boxing Day 2026? Free countdown plus a quick check to see if a sale price is really a deal.",
 "<p>See how many days are left until the big sales, then check any deal: enter the regular price, your target price and the sale price.</p>",
 """<div class="calc"><div id="cd" class="cd"></div>
<h3>Is it a real deal?</h3>
<div class="row"><label>Regular price<input id="bfr" type="number" step="0.01" placeholder="349.99"></label><label>Your target price<input id="bft" type="number" step="0.01" placeholder="249.99"></label><label>Sale price today<input id="bfs" type="number" step="0.01" placeholder="279.99"></label></div>
<div class="out" id="bfout">Enter the three prices.</div></div>
<script>
(function(){function bf(y){const d=new Date(y,10,1);const add=(4-d.getDay()+7)%7;return new Date(y,10,1+add+21+1);}
const now=new Date();let y=now.getFullYear();if(new Date(y,11,27)<now)y++;const B=bf(y),C=new Date(B.getFullYear(),B.getMonth(),B.getDate()+3),X=new Date(y,11,26);
const days=t=>Math.max(0,Math.ceil((t-new Date(now.getFullYear(),now.getMonth(),now.getDate()))/864e5));const f=t=>t.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric',year:'numeric'});
document.getElementById('cd').innerHTML=[['Black Friday',B],['Cyber Monday',C],['Boxing Day (UK & Canada)',X]].map(([n,t])=>`<div class="box"><div class="big">${days(t)}</div><div>days to <strong>${n}</strong></div><div class="mut">${f(t)}</div></div>`).join('');
function run(){const r=+bfr.value,t=+bft.value,s=+bfs.value,o=document.getElementById('bfout');if(!(r>0&&s>0)){o.innerHTML='Enter the three prices.';return;}
const save=r-s,pc=save/r*100;let v;if(t>0&&s<=t)v='<p class="win">BUY NOW: the price is at or below your target.</p>';else if(t>0&&s<=t*1.1)v='<p>Close to your target (within 10%). Check other stores first.</p>';else v='<p>Wait: the price is still above your target.</p>';
o.innerHTML=v+`<p>You save <strong>${save.toFixed(2)}</strong> (${pc.toFixed(0)}% off the regular price).</p>`;}
['bfr','bft','bfs'].forEach(i=>document.getElementById(i).addEventListener('input',run));})();
</script>""",
 "black-friday-deal-planner-2026", "free-black-friday-wishlist"),

("car-lease-vs-buy-calculator",
 "Car Lease vs Buy Calculator",
 "Car Lease vs Buy Calculator: Monthly Payment and True Cost",
 "Free lease vs buy calculator: compare a car loan and a lease side by side with monthly payment, total cost and value left at the end. Works in any currency.",
 "<p>Enter the car price and both offers. The calculator shows the monthly payment and the true cost of each option over the same number of months.</p>",
 """<div class="calc"><div class="row"><label>Car price (after discounts)<input id="cp" type="number" value="35000"></label><label>Down payment<input id="cd0" type="number" value="3000"></label><label>Sales tax / VAT % (0 if included)<input id="ct" type="number" value="7"></label></div>
<h3>Buy with a loan</h3><div class="row"><label>APR %<input id="ca" type="number" step="0.01" value="6.5"></label><label>Loan term (months)<input id="cn" type="number" value="60"></label><label>Value of the car at the end<input id="cr" type="number" value="17000"></label></div>
<h3>Lease</h3><div class="row"><label>Lease term (months)<input id="ln" type="number" value="36"></label><label>Residual value %<input id="lr" type="number" value="58"></label><label>Money factor (APR ÷ 2400)<input id="lm" type="number" step="0.00001" value="0.0025"></label><label>Fees due at signing<input id="lf" type="number" value="1500"></label></div>
<div class="out" id="cout"></div></div>
<script>
(function(){const g=i=>+document.getElementById(i).value||0;function run(){const P=g('cp'),D=g('cd0'),tx=g('ct')/100;
const fin=P*(1+tx)-D,r=g('ca')/1200,n=Math.max(1,g('cn'));const pay=r?fin*r/(1-Math.pow(1+r,-n)):fin/n;const totalBuy=D+pay*n-g('cr');
const N=Math.max(1,g('ln')),res=P*g('lr')/100,mf=g('lm');const dep=(P-D-res)/N,fee=(P-D+res)*mf,lp=(dep+fee)*(1+tx);const totalLease=D+g('lf')+lp*N;
const perMB=totalBuy/n,perML=totalLease/N;
document.getElementById('cout').innerHTML=`<table class="tbl"><tr><th></th><th>Buy (loan)</th><th>Lease</th></tr><tr><td>Monthly payment</td><td>${pay.toFixed(2)}</td><td>${lp.toFixed(2)}</td></tr><tr><td>Total paid minus value kept</td><td>${totalBuy.toFixed(0)}</td><td>${totalLease.toFixed(0)}</td></tr><tr><td>True cost per month</td><td><strong>${perMB.toFixed(2)}</strong></td><td><strong>${perML.toFixed(2)}</strong></td></tr></table><p class="win">${perMB<perML?'Buying':'Leasing'} is cheaper per month of use in this example.</p><p class="mut">Estimates only. Fuel, insurance and maintenance are not included; check final numbers with your dealer and lender.</p>`;}
document.querySelectorAll('.calc input').forEach(e=>e.addEventListener('input',run));run();})();
</script>""",
 "car-deal-analyzer", "free-simple-monthly-budget"),

("debt-snowball-calculator",
 "Debt Snowball vs Avalanche Calculator",
 "Snowball vs Avalanche Calculator: Which Pays Off Debt Faster?",
 "Free snowball vs avalanche calculator: enter up to 5 debts and an extra monthly payment to see which method gets you debt-free sooner and costs less interest.",
 "<p>Add your debts and how much extra you can pay each month. The calculator simulates the snowball (smallest balance first) and the avalanche (highest APR first) month by month and shows payoff time and total interest for each. New to these methods? Read <a href='../../guides/debt-snowball-vs-avalanche/'>debt snowball vs avalanche explained, with an example</a>.</p>",
 """<div class="calc"><div class="row head"><span>Debt</span><span>Balance</span><span>APR %</span><span>Minimum payment</span></div><div id="drows"></div>
<div class="row"><label>Extra payment per month<input id="dx" type="number" value="200"></label></div><div class="out" id="dout"></div></div>
<script>
(function(){const S=[['Credit card',4500,22.9,120],['Car loan',9800,7.5,260],['Medical bill',800,0,50],['',0,0,0],['',0,0,0]];
document.getElementById('drows').innerHTML=S.map((s,i)=>`<div class="row"><span><input id="dn${i}" value="${s[0]}" placeholder="Name"></span><span><input id="db${i}" type="number" value="${s[1]||''}"></span><span><input id="da${i}" type="number" step="0.1" value="${s[2]||''}"></span><span><input id="dm${i}" type="number" value="${s[3]||''}"></span></div>`).join('');
const g=i=>+document.getElementById(i).value||0;
function sim(order){let ds=[];for(let i=0;i<5;i++){const b=g('db'+i);if(b>0)ds.push({b,r:g('da'+i)/1200,m:g('dm'+i)});}if(!ds.length)return null;
ds.sort(order);const budget=ds.reduce((a,d)=>a+d.m,0)+g('dx');let month=0,interest=0;
while(ds.some(d=>d.b>0.005)&&month<600){month++;ds.forEach(d=>{if(d.b>0){const it=d.b*d.r;interest+=it;d.b+=it;}});let left=budget;ds.forEach(d=>{if(d.b>0){const p=Math.min(d.m,d.b);d.b-=p;left-=p;}});for(const d of ds){if(d.b>0&&left>0){const p=Math.min(left,d.b);d.b-=p;left-=p;}}}
return {month,interest};}
function run(){const s=sim((a,b)=>a.b-b.b),a=sim((x,y)=>y.r-x.r),o=document.getElementById('dout');if(!s){o.innerHTML='Enter at least one debt.';return;}
const fm=m=>m>=600?'more than 50 years (raise your payment)':`${Math.floor(m/12)} years ${m%12} months`;
o.innerHTML=`<table class="tbl"><tr><th></th><th>Snowball (smallest balance first)</th><th>Avalanche (highest APR first)</th></tr><tr><td>Debt-free in</td><td>${fm(s.month)}</td><td>${fm(a.month)}</td></tr><tr><td>Total interest</td><td>${s.interest.toFixed(0)}</td><td>${a.interest.toFixed(0)}</td></tr></table><p class="win">${a.interest<s.interest-1?'Avalanche saves '+(s.interest-a.interest).toFixed(0)+' in interest.':'Both methods cost about the same here; snowball gives quicker wins.'}</p>`;}
document.querySelectorAll('.calc input').forEach(e=>e.addEventListener('input',run));run();})();
</script>
<h2>Debt snowball vs avalanche: a worked example</h2>
<p>The default numbers above are a real example: a $4,500 credit card at 22.9% APR ($120 minimum), a $9,800 car loan at 7.5% ($260 minimum) and an $800 medical bill at 0% ($50 minimum), plus <strong>$200 extra</strong> a month. When a debt is paid off, its minimum payment rolls into the next one.</p>
<table class="tbl"><tr><th></th><th>Snowball (smallest balance first)</th><th>Avalanche (highest APR first)</th></tr><tr><td>First debt paid off</td><td>Medical bill in month 4</td><td>Medical bill in month 16</td></tr><tr><td>Credit card paid off</td><td>Month 17</td><td>Month 17</td></tr><tr><td>Debt-free in</td><td>2 years 4 months</td><td>2 years 3 months</td></tr><tr><td>Total interest</td><td>$1,991</td><td>$1,866</td></tr></table>
<p>Here the avalanche saves about <strong>$125</strong> and one month, while the snowball gives you a paid-off debt a full year sooner. Paying only the minimums (no extra $200) takes 3 years 9 months and about $3,944 in interest with either method - the extra payment matters far more than the method.</p>
<h2>Which method should you choose?</h2>
<ul><li><strong>Choose the avalanche</strong> if your highest-APR debt is also large (for example a big credit card balance) - that is where the interest savings grow.</li><li><strong>Choose the snowball</strong> if you have several small balances and need quick wins to stay motivated. The extra interest is often small, as in the example above.</li><li><strong>Either way</strong>, keep paying every minimum, stop adding new debt, and send every spare dollar to one target debt at a time.</li></ul>
<h2>Debt snowball vs avalanche FAQ</h2>
<h3>Is the debt snowball or avalanche faster?</h3><p>The avalanche is usually a little faster and cheaper because it attacks the most expensive interest first. The snowball pays off your first debt sooner. Enter your own debts above to see the difference for you.</p>
<h3>Does this calculator include the minimum payment rollover?</h3><p>Yes. Your total monthly budget stays the same (all minimums + your extra amount), so when one debt is gone its payment moves to the next debt automatically.</p>
<h3>Should I put 0% debts last?</h3><p>With the avalanche, 0% debts come last because they cost nothing. With the snowball they can come first if the balance is small. Watch the end date of any 0% promotional rate - after it ends the APR can jump.</p>
<h3>What is the difference between the debt snowball and the debt avalanche?</h3><p>Both pay every minimum and send all extra money to one target debt. The snowball targets the smallest balance first; the avalanche targets the highest interest rate (APR) first. Only the order is different.</p>
<h3>Which debts can I enter in this snowball vs avalanche calculator?</h3><p>Any debt with a balance, an APR and a minimum payment: credit cards, car loans, personal loans, student loans or medical bills. Enter up to 5 debts and the extra amount you can pay each month.</p>
<p>Want to track real payments month by month? Use the free <a href="../../free-debt-snowball-tracker/">Debt Snowball Tracker (Lite)</a> or plan your whole budget with the <a href="../budget-calculator-50-30-20/">50/30/20 calculator</a>.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"Is the debt snowball or avalanche faster?","acceptedAnswer":{"@type":"Answer","text":"The avalanche is usually slightly faster and cheaper because it pays the highest interest rate first; the snowball pays off the first debt sooner. In our example ($15,100 across 3 debts with $200 extra a month) the avalanche saved about $125 and one month."}},{"@type":"Question","name":"Does the calculator include the minimum payment rollover?","acceptedAnswer":{"@type":"Answer","text":"Yes. The total monthly budget stays the same, so when a debt is paid off its minimum payment moves to the next debt."}},{"@type":"Question","name":"What is the difference between the debt snowball and the debt avalanche?","acceptedAnswer":{"@type":"Answer","text":"Both pay every minimum and send all extra money to one target debt. The snowball targets the smallest balance first; the avalanche targets the highest interest rate (APR) first."}},{"@type":"Question","name":"Which debts can I enter in this snowball vs avalanche calculator?","acceptedAnswer":{"@type":"Answer","text":"Any debt with a balance, an APR and a minimum payment, such as credit cards, car loans, personal loans, student loans or medical bills. Enter up to 5 debts and your extra monthly payment."}},{"@type":"Question","name":"Should I put 0% debts last?","acceptedAnswer":{"@type":"Answer","text":"With the avalanche, 0% debts come last because they cost no interest. With the snowball a small 0% debt can come first. Watch for promotional 0% rates ending."}}]}</script>""",
 "debt-payoff-calculator", "free-debt-snowball-tracker"),

("mortgage-payment-calculator",
 "Mortgage Payment Calculator",
 "Mortgage Calculator with PMI, Taxes and Insurance",
 "Free mortgage calculator with PMI, taxes and insurance: full monthly payment (PITI + HOA), total interest, how PMI is calculated and when it goes away.",
 "<p>Enter the home price and loan details to see the full monthly payment, not just principal and interest.</p>",
 """<div class="calc"><div class="row"><label>Home price<input id="mp" type="number" value="400000"></label><label>Down payment %<input id="md" type="number" value="10"></label><label>Interest rate %<input id="mr" type="number" step="0.01" value="6.75"></label><label>Term (years)<input id="mt" type="number" value="30"></label></div>
<div class="row"><label>Property tax per year<input id="mx" type="number" value="4800"></label><label>Home insurance per year<input id="mi" type="number" value="1800"></label><label>PMI % per year (if down &lt; 20%)<input id="mm" type="number" step="0.01" value="0.6"></label><label>HOA per month<input id="mh" type="number" value="0"></label></div>
<div class="out" id="mout"></div></div>
<script>
(function(){const g=i=>+document.getElementById(i).value||0;function run(){const P=g('mp'),dp=g('md')/100,L=P*(1-dp),r=g('mr')/1200,n=g('mt')*12||1;
const pi=r?L*r/(1-Math.pow(1+r,-n)):L/n,tax=g('mx')/12,ins=g('mi')/12,pmi=dp<0.2?L*g('mm')/1200:0,hoa=g('mh'),tot=pi+tax+ins+pmi+hoa;
document.getElementById('mout').innerHTML=`<p class="win">Monthly payment: <strong>${tot.toFixed(2)}</strong></p><table class="tbl"><tr><td>Principal &amp; interest</td><td>${pi.toFixed(2)}</td></tr><tr><td>Property tax</td><td>${tax.toFixed(2)}</td></tr><tr><td>Insurance</td><td>${ins.toFixed(2)}</td></tr><tr><td>PMI</td><td>${pmi.toFixed(2)}</td></tr><tr><td>HOA</td><td>${hoa.toFixed(2)}</td></tr><tr><td>Loan amount</td><td>${L.toFixed(0)}</td></tr><tr><td>Total interest over the loan</td><td>${(pi*n-L).toFixed(0)}</td></tr></table><p class="mut">Estimate only, not lending advice.</p>`;}
document.querySelectorAll('.calc input').forEach(e=>e.addEventListener('input',run));run();})();
</script>
<h2>How PMI is calculated</h2>
<p>PMI (private mortgage insurance) is usually added to a conventional loan when your down payment is less than 20%. It is quoted as a yearly percentage of the loan amount and paid monthly. The rate depends mainly on your credit score and down payment, so use the rate from your lender's quote if you have one.</p>
<p><strong>Example with the default numbers:</strong> a $400,000 home with 10% down is a $360,000 loan. PMI at 0.6% a year is $2,160, or <strong>$180 a month</strong>.</p>
<h2>Example: full monthly payment with PMI and taxes</h2>
<table class="tbl"><tr><th></th><th>10% down ($360,000 loan)</th><th>20% down ($320,000 loan)</th></tr><tr><td>Principal &amp; interest (6.75%, 30 years)</td><td>$2,334.95</td><td>$2,075.51</td></tr><tr><td>Property tax ($4,800/yr)</td><td>$400.00</td><td>$400.00</td></tr><tr><td>Home insurance ($1,800/yr)</td><td>$150.00</td><td>$150.00</td></tr><tr><td>PMI (0.6%/yr)</td><td>$180.00</td><td>$0.00</td></tr><tr><td><strong>Total per month</strong></td><td><strong>$3,064.95</strong></td><td><strong>$2,625.51</strong></td></tr></table>
<p>The extra 10% down payment lowers the monthly payment by about $439 in this example: $259 less principal and interest plus no PMI.</p>
<h2>Mortgage calculator FAQ</h2>
<h3>When does PMI go away?</h3><p>On most US conventional loans you can ask the lender to cancel PMI once your balance reaches 80% of the home's original value, and it normally ends automatically at 78% (Homeowners Protection Act). FHA loans use a different mortgage insurance (MIP) with its own rules.</p>
<h3>Does this mortgage calculator include taxes and insurance?</h3><p>Yes. It adds property tax, home insurance, PMI and HOA to principal and interest, so the result is close to the full monthly payment (often called PITI). Check your county's property tax rate and get an insurance quote for exact numbers.</p>
<h3>How much house can I afford?</h3><p>A common rule of thumb is to keep the full housing payment at or below about 28% of gross monthly income. Try the <a href="../budget-calculator-50-30-20/">50/30/20 budget calculator</a> to see how the payment fits your budget.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"How is PMI calculated?","acceptedAnswer":{"@type":"Answer","text":"PMI is a yearly percentage of the loan amount, paid monthly. A $360,000 loan with PMI at 0.6% a year costs $2,160 a year, or $180 a month."}},{"@type":"Question","name":"When does PMI go away?","acceptedAnswer":{"@type":"Answer","text":"On most US conventional loans you can request cancellation at 80% of the original home value, and it normally ends automatically at 78% under the Homeowners Protection Act. FHA loans use MIP with different rules."}},{"@type":"Question","name":"Does this mortgage calculator include taxes and insurance?","acceptedAnswer":{"@type":"Answer","text":"Yes. It adds property tax, home insurance, PMI and HOA to principal and interest to estimate the full monthly payment (PITI)."}}]}</script>""",
 "home-buying-planner-mortgage-calculator", "free-simple-monthly-budget"),

("budget-calculator-50-30-20",
 "50/30/20 Budget Calculator",
 "50/30/20 Calculator: Monthly, Biweekly or Weekly Pay",
 "Free 50/30/20 calculator (50 30 20 budget rule): enter your take-home pay and see what goes to needs, wants and savings per paycheck and per month.",
 "<p>The 50/30/20 rule splits take-home pay into 50% needs, 30% wants and 20% savings and debt payoff. Adjust the percentages if your situation is different.</p>",
 """<div class="calc"><div class="row"><label>Take-home pay<input id="bp" type="number" value="4000"></label><label>Paid<select id="bf"><option value="12">Monthly</option><option value="26">Every 2 weeks</option><option value="52">Weekly</option><option value="24">Twice a month</option></select></label></div>
<div class="row"><label>Needs %<input id="b1" type="number" value="50"></label><label>Wants %<input id="b2" type="number" value="30"></label><label>Savings & debt %<input id="b3" type="number" value="20"></label></div><div class="out" id="bout"></div></div>
<script>
(function(){const g=i=>+document.getElementById(i).value||0;function run(){const p=g('bp'),f=+document.getElementById('bf').value,m=p*f/12,a=[g('b1'),g('b2'),g('b3')],s=a[0]+a[1]+a[2];
const L=['Needs (rent, bills, groceries, transport)','Wants (eating out, fun, shopping)','Savings and extra debt payments'];
document.getElementById('bout').innerHTML=(s!==100?`<p>Your percentages add up to ${s}%, not 100%.</p>`:'')+`<table class="tbl"><tr><th></th><th>Per paycheck</th><th>Per month</th></tr>`+a.map((x,i)=>`<tr><td>${L[i]}</td><td>${(p*x/100).toFixed(2)}</td><td><strong>${(m*x/100).toFixed(2)}</strong></td></tr>`).join('')+'</table>';}
document.querySelectorAll('.calc input,.calc select').forEach(e=>e.addEventListener('input',run));run();})();
</script>
<h2>50/30/20 calculator for biweekly pay: an example</h2>
<p>If you take home $2,000 every two weeks, you get 26 paychecks a year, so your real monthly take-home pay is $2,000 &times; 26 &divide; 12 = <strong>$4,333.33</strong>, not $4,000. Choose "Every 2 weeks" above and the calculator does this conversion for you.</p>
<table class="tbl"><tr><th>Bucket</th><th>Per $2,000 paycheck</th><th>Per month</th></tr><tr><td>Needs (50%)</td><td>$1,000.00</td><td>$2,166.67</td></tr><tr><td>Wants (30%)</td><td>$600.00</td><td>$1,300.00</td></tr><tr><td>Savings &amp; debt payoff (20%)</td><td>$400.00</td><td>$866.67</td></tr></table>
<p>With biweekly pay, two months of the year have a third paycheck (see <a href="../three-paycheck-months-calculator/">which months have 3 paychecks in 2027</a>). Many people send that whole extra paycheck to savings or debt payoff instead of spreading it out.</p>
<h2>50/30/20 calculator for the UK (and any currency)</h2>
<p>The calculator works in pounds, euros or dollars: just type your take-home pay. In the UK use your monthly net pay after Income Tax, National Insurance, student loan and workplace pension. Example: with &pound;2,400 take-home a month, the split is &pound;1,200 for needs, &pound;720 for wants and &pound;480 for savings and paying off debt. Paid every four weeks? Choose "Every 2 weeks", enter two payslips added together, or simply enter one payslip x 13 / 12 as monthly pay.</p>
<h2>What counts as needs, wants and savings?</h2>
<ul><li><strong>Needs (50%)</strong>: rent or mortgage, utilities (track them with a <a href="../../utility-bill-energy-usage-tracker/">utility bill spreadsheet</a>), groceries, insurance, transport to work, minimum debt payments, childcare.</li><li><strong>Wants (30%)</strong>: eating out, streaming and subscriptions, hobbies, travel, shopping, gifts.</li><li><strong>Savings and debt (20%)</strong>: emergency fund, retirement, sinking funds, and any debt payment above the minimum.</li></ul>
<h2>50/30/20 rule FAQ</h2>
<h3>Is the 50/30/20 rule based on gross or net income?</h3><p>On take-home (net) pay: what lands in your bank account after tax and payroll deductions. If your employer already takes out retirement savings, you can count that toward the 20%.</p>
<h3>What if my needs are more than 50%?</h3><p>That is common with high rent. Change the percentages above, for example 60/20/20 or 70/10/20, and keep the savings part as high as you can. The calculator warns you if the three numbers do not add up to 100%.</p>
<h3>Does the 50/30/20 calculator work in the UK?</h3><p>Yes. The rule is the same in any country: enter your monthly take-home pay in pounds (after tax, National Insurance and pension) and read the results in pounds.</p>
<h3>What is the 50/30/20 split of $3,000 a month?</h3><p>$1,500 for needs (50%), $900 for wants (30%) and $600 for savings and extra debt payments (20%). For any amount, multiply your take-home pay by 0.5, 0.3 and 0.2.</p>
<h3>Is a 50/20/30 calculator the same as 50/30/20?</h3><p>Yes. Some people write the rule as 50/20/30, but it is the same split: 50% needs, 30% wants and 20% savings. Enter your own percentages above if you want a different split.</p>
<h3>Do debt payments go in needs or savings?</h3><p>Minimum payments are needs. Anything extra you pay to clear debt faster belongs in the 20%. To see which debt to pay first, try the <a href="../debt-snowball-calculator/">debt snowball vs avalanche calculator</a>.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"Is the 50/30/20 rule based on gross or net income?","acceptedAnswer":{"@type":"Answer","text":"On take-home (net) pay: what lands in your bank account after tax and payroll deductions. Retirement savings taken from your paycheck can count toward the 20%."}},{"@type":"Question","name":"How do I use the 50/30/20 rule with biweekly pay?","acceptedAnswer":{"@type":"Answer","text":"Multiply one paycheck by 26 and divide by 12 to get monthly take-home pay. For a $2,000 biweekly paycheck that is $4,333.33 a month: $2,166.67 needs, $1,300 wants and $866.67 savings."}},{"@type":"Question","name":"Does the 50/30/20 calculator work in the UK?","acceptedAnswer":{"@type":"Answer","text":"Yes. Enter your monthly take-home pay in pounds after tax, National Insurance and pension; the split works the same in any currency."}},{"@type":"Question","name":"What is the 50/30/20 split of $3,000 a month?","acceptedAnswer":{"@type":"Answer","text":"$1,500 for needs (50%), $900 for wants (30%) and $600 for savings and extra debt payments (20%)."}},{"@type":"Question","name":"Is a 50/20/30 calculator the same as 50/30/20?","acceptedAnswer":{"@type":"Answer","text":"Yes. It is the same split written in a different order: 50% needs, 30% wants and 20% savings."}},{"@type":"Question","name":"What if my needs are more than 50%?","acceptedAnswer":{"@type":"Answer","text":"Adjust the split, for example 60/20/20 or 70/10/20, and keep the savings part as high as you can."}}]}</script>""",
 "paycheck-budget-planner", "free-simple-monthly-budget"),

("christmas-budget-calculator",
 "Christmas Budget Calculator",
 "Christmas Budget Calculator: How Much to Spend per Person on Gifts",
 "Free Christmas budget calculator: take food, decorations and travel off your total, then see how much to spend per person on close family, friends and small gifts.",
 "<p>Start with the total you can spend without borrowing. Take off the non-gift costs, then share the rest across your gift list. Close family can get a bigger share than friends and coworkers.</p>",
 """<div class="calc"><div class="row"><label>Total Christmas budget<input id="xt" type="number" value="800"></label><label>Food &amp; hosting<input id="xf" type="number" value="150"></label><label>Decorations, cards &amp; wrapping<input id="xd" type="number" value="60"></label><label>Travel<input id="xv" type="number" value="0"></label></div>
<div class="row"><label>Close family (big gifts)<input id="xa" type="number" value="4"></label><label>Friends &amp; relatives<input id="xb" type="number" value="5"></label><label>Small gifts (coworkers, teachers, neighbours)<input id="xc" type="number" value="6"></label></div>
<div class="out" id="xout"></div></div>
<script>
(function(){var g=function(i){return +document.getElementById(i).value||0;};function m(v){return v.toFixed(2);}
function run(){var left=g('xt')-g('xf')-g('xd')-g('xv'),a=g('xa'),b=g('xb'),c=g('xc'),w=a*3+b*1.5+c*0.5,o=document.getElementById('xout');
if(left<=0){o.innerHTML='<p>Your non-gift costs already use the whole budget. Raise the total or cut food, decorations or travel.</p>';return;}
if(w<=0){o.innerHTML='<p class="win">Gift budget: <strong>'+m(left)+'</strong></p><p>Add the number of people you buy for.</p>';return;}
var u=left/w;o.innerHTML='<p class="win">Gift budget: <strong>'+m(left)+'</strong></p><table class="tbl"><tr><th>Who</th><th>People</th><th>Each</th><th>Total</th></tr><tr><td>Close family</td><td>'+a+'</td><td><strong>'+m(u*3)+'</strong></td><td>'+m(u*3*a)+'</td></tr><tr><td>Friends &amp; relatives</td><td>'+b+'</td><td><strong>'+m(u*1.5)+'</strong></td><td>'+m(u*1.5*b)+'</td></tr><tr><td>Small gifts</td><td>'+c+'</td><td><strong>'+m(u*0.5)+'</strong></td><td>'+m(u*0.5*c)+'</td></tr></table><p class="mut">Close family gets 2x a friend and 6x a small gift. Change the numbers to fit your family.</p>';}
document.querySelectorAll('.calc input').forEach(function(e){e.addEventListener('input',run);});run();})();
</script>
<h2>Christmas budget calculator example</h2>
<p>Total budget $800. Food and hosting $150, decorations, cards and wrapping $60, no travel: <strong>$590 left for gifts</strong>. You buy for 4 close family, 5 friends and relatives and 6 small gifts. Shares: 4 &times; 3 + 5 &times; 1.5 + 6 &times; 0.5 = 22.5, so one share is $590 &divide; 22.5 = $26.22.</p>
<table class="tbl"><tr><th>Who</th><th>People</th><th>Each</th><th>Total</th></tr><tr><td>Close family</td><td>4</td><td>$78.67</td><td>$314.67</td></tr><tr><td>Friends &amp; relatives</td><td>5</td><td>$39.33</td><td>$196.67</td></tr><tr><td>Small gifts</td><td>6</td><td>$13.11</td><td>$78.67</td></tr><tr><td><strong>Total</strong></td><td>15</td><td></td><td><strong>$590.00</strong></td></tr></table>
<p>Next step: write each name and limit in the <a href="../../free-christmas-gift-list-budget/">free Christmas gift list &amp; budget spreadsheet</a> and track every gift as you buy it. The <a href="../../guides/christmas-budget-how-much-to-spend-on-gifts/">5-step Christmas budget guide</a> explains the method. Buying for kids? Our <a href="../../qbgmon/">free Christmas activities for kids printable sampler</a> keeps them busy at no cost.</p>
<h2>Christmas budget calculator FAQ</h2>
<h3>How do I calculate my Christmas budget?</h3><p>Start with the amount you can pay from savings and this month's income without borrowing. Subtract non-gift costs (food and hosting, decorations, cards, wrapping, postage and travel). What is left is your gift budget, which you then split across everyone on your list.</p>
<h3>How much should I spend per person on Christmas gifts?</h3><p>There is no single right number; it depends on your gift budget and how many people you buy for. This calculator gives close family 3 shares, friends and relatives 1.5 shares and small gifts 0.5 shares. With a $590 gift budget, 4 close family, 5 friends and 6 small gifts, that is about $78.67, $39.33 and $13.11 each.</p>
<h3>What should a Christmas budget include?</h3><p>Gifts, food and hosting, decorations, cards, wrapping paper, postage, travel to see family, and holiday events. Setting an amount for each non-gift cost first stops them from quietly eating into the gift money.</p>
<h3>What if my Christmas budget is too small for my gift list?</h3><p>Shorten the list, suggest Secret Santa for a bigger group, give one shared family gift instead of several, or lower the small-gift amount for coworkers, teachers and neighbours. Then run the numbers again.</p>
<h3>Does this Christmas budget calculator save my numbers?</h3><p>No. The calculation runs in your browser and nothing you type is sent or stored. To keep a full gift list, use the free Christmas gift list and budget spreadsheet.</p>
<script type="application/ld+json">{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "How do I calculate my Christmas budget?", "acceptedAnswer": {"@type": "Answer", "text": "Start with the amount you can pay from savings and this month's income without borrowing. Subtract non-gift costs (food and hosting, decorations, cards, wrapping, postage and travel). What is left is your gift budget, which you then split across everyone on your list."}}, {"@type": "Question", "name": "How much should I spend per person on Christmas gifts?", "acceptedAnswer": {"@type": "Answer", "text": "There is no single right number; it depends on your gift budget and how many people you buy for. This calculator gives close family 3 shares, friends and relatives 1.5 shares and small gifts 0.5 shares. With a $590 gift budget, 4 close family, 5 friends and 6 small gifts, that is about $78.67, $39.33 and $13.11 each."}}, {"@type": "Question", "name": "What should a Christmas budget include?", "acceptedAnswer": {"@type": "Answer", "text": "Gifts, food and hosting, decorations, cards, wrapping paper, postage, travel to see family, and holiday events. Setting an amount for each non-gift cost first stops them from quietly eating into the gift money."}}, {"@type": "Question", "name": "What if my Christmas budget is too small for my gift list?", "acceptedAnswer": {"@type": "Answer", "text": "Shorten the list, suggest Secret Santa for a bigger group, give one shared family gift instead of several, or lower the small-gift amount for coworkers, teachers and neighbours. Then run the numbers again."}}, {"@type": "Question", "name": "Does this Christmas budget calculator save my numbers?", "acceptedAnswer": {"@type": "Answer", "text": "No. The calculation runs in your browser and nothing you type is sent or stored. To keep a full gift list, use the free Christmas gift list and budget spreadsheet."}}]}</script>""",
 "2026-holiday-spending-control-center", "free-christmas-gift-list-budget"),

("gig-driver-earnings-calculator",
 "Gig Driver Earnings Calculator",
 "Gig Driver Earnings Calculator: Real Hourly Pay After Gas and Mileage",
 "Free calculator for Uber, Lyft, DoorDash and Instacart drivers: see your real hourly pay after gas and car costs, plus your estimated mileage deduction.",
 "<p>App payouts look higher than what you really keep. Enter a week of driving to see your profit per hour and per mile after gas and other car costs, and a mileage deduction estimate.</p>",
 """<div class="calc"><div class="row"><label>Payouts incl. tips<input id="ge" type="number" value="850"></label><label>Hours online<input id="gh" type="number" value="35"></label><label>Miles driven<input id="gm" type="number" value="620"></label></div>
<div class="row"><label>Fuel price per gallon<input id="gp" type="number" step="0.01" value="3.40"></label><label>Car MPG<input id="gg" type="number" value="28"></label><label>Other car cost per mile (wear, repairs)<input id="gw" type="number" step="0.01" value="0.10"></label><label>Mileage rate per mile for deduction (check irs.gov)<input id="gr" type="number" step="0.005" value="0.70"></label></div>
<div class="out" id="gout"></div></div>
<script>
(function(){var g=function(i){return +document.getElementById(i).value||0;};function m(v){return v.toFixed(2);}
function run(){var e=g('ge'),h=g('gh'),mi=g('gm'),fuel=g('gg')>0?mi/g('gg')*g('gp'):0,wear=mi*g('gw'),net=e-fuel-wear,o=document.getElementById('gout');
o.innerHTML='<table class="tbl"><tr><td>Fuel cost</td><td>'+m(fuel)+'</td></tr><tr><td>Other car costs</td><td>'+m(wear)+'</td></tr><tr><td>Profit after car costs</td><td><strong>'+m(net)+'</strong></td></tr><tr><td>Real pay per hour</td><td><strong>'+(h>0?m(net/h):'-')+'</strong> (app shows '+(h>0?m(e/h):'-')+')</td></tr><tr><td>Profit per mile</td><td>'+(mi>0?m(net/mi):'-')+'</td></tr><tr><td>Estimated mileage deduction</td><td>'+m(mi*g('gr'))+'</td></tr></table><p class="mut">Estimates only, not tax advice. Keep a mileage log; in the USA the IRS standard mileage rate changes each year.</p>';}
document.querySelectorAll('.calc input').forEach(function(e){e.addEventListener('input',run);});run();})();
</script>""",
 "gig-driver-mileage-earnings-tracker", "free-simple-monthly-budget"),
("three-paycheck-months-calculator",
 "3 Paycheck Months Calculator 2027",
 "3 Paycheck Months 2027: Which Months Have 3 Pay Periods? (Calculator)",
 "3 paycheck months 2027: biweekly Fridays from Jan 1 get January, July and December (27 checks); from Jan 8, April and October. Full table for every payday.",
 "<p>If you are paid every two weeks, most months have two paydays but two (sometimes three) months have three. Enter any recent payday and the calculator lists every payday in the year, highlights the 3-paycheck months and suggests what to do with the extra money.</p>",
 """<div class="calc"><div class="row"><label>One of your paydays<input id="tp" type="date" value="2027-01-08"></label><label>Year<select id="ty"><option>2026</option><option selected>2027</option><option>2028</option></select></label><label>Take-home pay per paycheck<input id="ta" type="number" value="2000"></label><label>Paid<select id="tf"><option value="14">Every 2 weeks</option><option value="7">Every week</option></select></label></div>
<div class="out" id="tout"></div></div>
<script>
(function(){var M=['January','February','March','April','May','June','July','August','September','October','November','December'];
function m(v){return v.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});}
function run(){var o=document.getElementById('tout'),v=document.getElementById('tp').value,y=+document.getElementById('ty').value,a=+document.getElementById('ta').value||0,step=+document.getElementById('tf').value;
if(!v){o.innerHTML='Pick one of your paydays.';return;}var p=v.split('-'),d=new Date(+p[0],+p[1]-1,+p[2]);
while(d.getFullYear()>=y)d.setDate(d.getDate()-step);while(d.getFullYear()<y)d.setDate(d.getDate()+step);
var by={},n=0;while(d.getFullYear()===y){var k=d.getMonth();(by[k]=by[k]||[]).push(d.getDate());n++;d.setDate(d.getDate()+step);}
var usual=step===14?2:4,extra=[];for(var i=0;i<12;i++){if((by[i]||[]).length>usual)extra.push(M[i]);}
var rows='';for(var i=0;i<12;i++){var l=by[i]||[],hi=l.length>usual;rows+='<tr'+(hi?' style="background:#ecfdf5;font-weight:700"':'')+'><td>'+M[i]+'</td><td>'+l.join(', ')+'</td><td>'+l.length+(hi?' (extra!)':'')+'</td><td>'+m(l.length*a)+'</td></tr>';}
var ex=extra.length*a;
o.innerHTML='<p class="win">'+y+': '+n+' paychecks. '+(extra.length?(step===14?'3':'5')+'-paycheck months: <strong>'+extra.join(', ')+'</strong>':'No extra-paycheck months')+'</p>'+
'<p>Normal monthly budget: plan on '+usual+' paychecks = <strong>'+m(usual*a)+'</strong> a month. Extra paychecks in the year: <strong>'+m(ex)+'</strong>'+(ex>0?' (50/30/20 split: '+m(ex*.5)+' needs or bills ahead, '+m(ex*.3)+' wants, '+m(ex*.2)+' savings - or put all of it toward savings and debt).':'.')+'</p>'+
'<table class="tbl"><tr><th>Month</th><th>Paydays</th><th>Count</th><th>Take-home</th></tr>'+rows+'</table>';}
document.querySelectorAll('.calc input,.calc select').forEach(function(e){e.addEventListener('input',run);e.addEventListener('change',run);});run();})();
</script>
<h2>Which months have 3 paychecks in 2027?</h2>
<p>It depends on the date of your first biweekly payday in 2027. Every biweekly schedule starts on one of these 14 days, so find yours below:</p>
<table class="tbl"><tr><th>First payday of 2027</th><th>Paychecks in 2027</th><th>3-paycheck months (3 pay periods)</th></tr><tr><td>Friday, January 1</td><td>27</td><td>January, July, December</td></tr><tr><td>Saturday, January 2</td><td>26</td><td>January, July</td></tr><tr><td>Sunday, January 3</td><td>26</td><td>January, August</td></tr><tr><td>Monday, January 4</td><td>26</td><td>March, August</td></tr><tr><td>Tuesday, January 5</td><td>26</td><td>March, August</td></tr><tr><td>Wednesday, January 6</td><td>26</td><td>March, September</td></tr><tr><td>Thursday, January 7</td><td>26</td><td>April, September</td></tr><tr><td>Friday, January 8</td><td>26</td><td>April, October</td></tr><tr><td>Saturday, January 9</td><td>26</td><td>May, October</td></tr><tr><td>Sunday, January 10</td><td>26</td><td>May, October</td></tr><tr><td>Monday, January 11</td><td>26</td><td>May, November</td></tr><tr><td>Tuesday, January 12</td><td>26</td><td>June, November</td></tr><tr><td>Wednesday, January 13</td><td>26</td><td>June, December</td></tr><tr><td>Thursday, January 14</td><td>26</td><td>July, December</td></tr></table>
<p>Paid on a different day? Enter one of your own paydays above and the calendar updates instantly.</p>
<h2>How to budget with biweekly pay</h2>
<ul><li><strong>Budget on two paychecks a month.</strong> Your normal monthly budget should only count two paychecks. The third one is a bonus.</li><li><strong>Give the extra paycheck a job before it arrives:</strong> emergency fund, an extra debt payment, sinking funds for Christmas or car repairs, or next month's rent paid early.</li><li><strong>Know your real monthly income.</strong> One paycheck x 26 / 12 is your average monthly take-home pay. Try the <a href="../budget-calculator-50-30-20/">50/30/20 calculator</a> with "Every 2 weeks" to see the split.</li></ul>
<h2>3 paycheck months FAQ</h2>
<h3>How many paychecks are in 2027 if I am paid biweekly?</h3><p>Usually 26. If your first payday is January 1, 2027 (a Friday), you get 27 paychecks, because December 31, 2027 is also a payday.</p>
<h3>Are there any 3 paycheck months in 2027?</h3><p>Yes. Everyone paid every two weeks gets at least two 3-paycheck months in 2027. Biweekly Fridays starting January 1: January, July and December (three months). Starting January 8: April and October. Use the calculator above with your own payday.</p>
<h3>How many 3 paycheck months are in 2027?</h3><p>Two or three, depending on your first payday. If your first 2027 payday is January 1 you get three (January, July, December) and 27 paychecks in total; most other schedules get two.</p>
<h3>Which months in 2027 have 3 pay periods?</h3><p>If you are paid biweekly on Fridays starting January 8, 2027, April and October have 3 pay periods; starting January 1, January, July and December do (27 paychecks). Other paydays: find your first 2027 payday in the table above, for example Thursday January 7 gives April and September.</p>
<h3>Why do some months have three paychecks?</h3><p>A year has 52 weeks plus one or two days, so 26 biweekly paydays do not fit evenly into 12 months. Two months (sometimes three) get an extra payday.</p>
<h3>What should I do with a 3rd paycheck?</h3><p>Many people use it for savings, extra debt payments or sinking funds instead of everyday spending. Pay down the debt that the <a href="../debt-snowball-calculator/">debt snowball vs avalanche calculator</a> says to pay first.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"How many paychecks are in 2027 if I am paid biweekly?","acceptedAnswer":{"@type":"Answer","text":"Usually 26. If your first payday is Friday, January 1, 2027, you get 27 paychecks because December 31, 2027 is also a payday."}},{"@type":"Question","name":"Which months have 3 paychecks in 2027?","acceptedAnswer":{"@type":"Answer","text":"It depends on your schedule. Biweekly Fridays starting January 1, 2027: January, July and December. Biweekly Fridays starting January 8, 2027: April and October."}},{"@type":"Question","name":"Are there any 3 paycheck months in 2027?","acceptedAnswer":{"@type":"Answer","text":"Yes. Biweekly paid workers get at least two 3-paycheck months in 2027. Biweekly Fridays starting January 1: January, July and December. Starting January 8: April and October."}},{"@type": "Question", "name": "Which months in 2027 have 3 pay periods?", "acceptedAnswer": {"@type": "Answer", "text": "If you are paid biweekly on Fridays starting January 8, 2027, April and October have 3 pay periods; starting January 1, January, July and December do (27 paychecks). Other paydays: find your first 2027 payday in the table above, for example Thursday January 7 gives April and September."}},{"@type":"Question","name":"What should I do with a 3rd paycheck?","acceptedAnswer":{"@type":"Answer","text":"Budget on two paychecks a month and give the extra one a job: emergency fund, extra debt payments or sinking funds."}}]}</script>""",
 "paycheck-budget-planner", "free-paycheck-budget"),

("freelance-rate-calculator",
 "Freelance Rate Calculator",
 "Freelance Rate Calculator: Hourly Rate, Day Rate & Project Price",
 "Free freelance rate calculator and pricing calculator: turn your income goal, costs, tax and billable hours into a minimum hourly rate, day rate and project quote. Works in any currency (US, UK, Canada, Australia, India).",
 "<p>Most freelancers set their rate by guessing or copying others. This free freelance pricing calculator works backwards from the money you need: your take-home income goal, business costs and tax, divided by the hours you can really bill. You get a <strong>minimum hourly rate</strong> (below this you lose money), a <strong>recommended rate</strong>, a <strong>day rate</strong> and a <strong>project price</strong> for any job.</p><p class=\"win\"><strong>Prefer Excel?</strong> <a href=\"../../files/Free-Freelance-Rate-Calculator-Lite.xlsx\" download>Download the free Freelance Rate Calculator (Excel, .xlsx)</a> - same formulas, works offline in Excel or Google Sheets, no sign-up.</p>",
 """<div class="calc"><div class="row"><label>Yearly take-home income goal<input id="fi" type="number" value="60000"></label><label>Business costs per year (software, equipment, insurance)<input id="fc" type="number" value="6000"></label><label>Tax and social security %<input id="ft" type="number" value="25"></label></div>
<div class="row"><label>Weeks off per year (holidays, sick days)<input id="fw" type="number" value="6"></label><label>Working hours per week<input id="fh" type="number" value="40"></label><label>Billable share of hours %<input id="fb" type="number" value="60"></label></div>
<div class="row"><label>Profit / safety buffer %<input id="fp" type="number" value="20"></label><label>Hours in a working day<input id="fd" type="number" value="8"></label><label>Hours for a project quote<input id="fq" type="number" value="25"></label><label>Contingency on quotes %<input id="fx" type="number" value="15"></label></div>
<div class="out" id="fout"></div></div>
<script>
(function(){var g=function(i){return +document.getElementById(i).value||0};var m=function(x){return x.toLocaleString(undefined,{maximumFractionDigits:0})};var m2=function(x){return x.toLocaleString(undefined,{minimumFractionDigits:2,maximumFractionDigits:2})};
function run(){var o=document.getElementById('fout');var tax=Math.min(g('ft'),90)/100;var rev=(g('fi')+g('fc'))/(1-tax);var weeks=Math.max(0,52-g('fw'));var bill=weeks*g('fh')*g('fb')/100;
if(bill<=0){o.innerHTML='Enter your working weeks, hours and billable share.';return;}
var min=rev/bill,rec=min*(1+g('fp')/100),day=rec*g('fd'),proj=rec*g('fq')*(1+g('fx')/100);
o.innerHTML='<p class="win">Recommended rate: <strong>'+m2(rec)+' per hour</strong> &middot; minimum '+m2(min)+' per hour</p>'+
'<table class="tbl"><tr><td>Revenue needed per year (before tax)</td><td><strong>'+m(rev)+'</strong></td></tr><tr><td>Billable hours per year</td><td>'+m(bill)+' ('+weeks+' weeks)</td></tr><tr><td>Day rate ('+g('fd')+' h)</td><td><strong>'+m(day)+'</strong></td></tr><tr><td>Week rate (5 days)</td><td>'+m(day*5)+'</td></tr><tr><td>Project price for '+g('fq')+' hours (+'+g('fx')+'% contingency)</td><td><strong>'+m(proj)+'</strong></td></tr><tr><td>Monthly revenue target</td><td>'+m(rev/12)+'</td></tr></table>'+
'<p class="mut">Estimates only. Tax rates differ by country and income; check with your accountant.</p>';}
document.querySelectorAll('.calc input').forEach(function(e){e.addEventListener('input',run)});run();})();
</script>
<h2>How to calculate your freelance hourly rate</h2>
<ol><li><strong>Start with your income goal</strong>: what you want to take home in a year, like a salary.</li><li><strong>Add business costs</strong>: software, equipment, insurance, accounting, internet, training.</li><li><strong>Gross it up for tax</strong>: revenue needed = (income + costs) &divide; (1 &minus; tax rate).</li><li><strong>Count only billable hours</strong>: emails, sales calls, invoicing and admin are not billable. Most freelancers bill 50-70% of their working time.</li><li><strong>Divide</strong>: revenue needed &divide; billable hours = your minimum hourly rate. Add a buffer for slow months and late payers.</li></ol>
<p>Example: $60,000 take-home + $6,000 costs at 25% tax = $88,000 revenue. 46 weeks &times; 40 hours &times; 60% billable = 1,104 hours. Minimum rate $79.71 per hour; with a 20% buffer, about <strong>$95.65 per hour</strong> or $765 a day.</p>
<h2>Freelance pricing: hourly, day rate or project price?</h2>
<p>Use your hourly rate as the floor, then quote by the day or by the project when you can. A project price = estimated hours &times; rate + 10-20% contingency for revisions and scope creep. If a client pushes for a lower price, reduce the scope, not the rate.</p>
<h2>Freelance rate calculator FAQ</h2>
<h3>Does this freelance rate calculator work in the UK, Canada, Australia or India?</h3><p>Yes. It works in any currency. Enter your income goal and costs in your currency and use your own combined income tax and social security / National Insurance rate.</p>
<h3>What billable percentage should I use?</h3><p>New freelancers often bill 40-60% of their hours; established freelancers with steady clients reach 60-75%. If you are unsure, start with 50-60%.</p>
<h3>Can I download this freelance pricing calculator?</h3><p>Yes. <a href="../../files/Free-Freelance-Rate-Calculator-Lite.xlsx" download>Download the free Excel version</a> (one sheet, same formulas, no sign-up). The <a href="../../dazzx/">Freelance Pricing Calculator &amp; Quote Builder</a> is the Excel version: rate calculator, quote builder, package pricing and a client price-increase script. Track the invoices you send with the free <a href="../../free-invoice-tracker/">Invoice Tracker (Lite)</a>.</p>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"How do I calculate my freelance hourly rate?","acceptedAnswer":{"@type":"Answer","text":"Add your yearly income goal and business costs, divide by (1 minus your tax rate) to get the revenue you need, then divide by your billable hours per year. Add a 10-20% buffer for slow months."}},{"@type":"Question","name":"Does this freelance rate calculator work in the UK, Canada, Australia or India?","acceptedAnswer":{"@type":"Answer","text":"Yes. It works in any currency. Enter your income goal and costs in your currency and use your own combined income tax and social security rate."}},{"@type":"Question","name":"What billable percentage should I use?","acceptedAnswer":{"@type":"Answer","text":"New freelancers often bill 40-60% of their hours; established freelancers with steady clients reach 60-75%."}},{"@type":"Question","name":"Can I download this freelance pricing calculator?","acceptedAnswer":{"@type":"Answer","text":"Yes. A free Excel version (.xlsx) with the same formulas can be downloaded from this page with no sign-up. The full Freelance Pricing Calculator & Quote Builder is an Excel version with a rate calculator, quote builder and package pricing."}}]}</script>""",
 "dazzx", "free-invoice-tracker"),
]

TOOL_CSS = """.calc{background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px;margin:20px 0}
.calc .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:8px 0}.calc .row.head{font-weight:700;color:var(--mut);font-size:14px}
.calc label{display:flex;flex-direction:column;font-size:14px;color:var(--mut);gap:4px}.calc input,.calc select{font:inherit;padding:9px 10px;border:1px solid #cbd5e1;border-radius:8px;width:100%;background:#fefce8;color:#0f172a}
.calc h3{margin:18px 0 4px}.out{margin-top:16px;padding:14px;background:#f1f5f9;border-radius:10px}.win{color:#166534;font-weight:700;font-size:18px}
.tbl{border-collapse:collapse;width:100%;margin:8px 0}.tbl td,.tbl th{border-bottom:1px solid var(--line);padding:8px;text-align:left}.mut{color:var(--mut);font-size:14px}
.cd{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}.cd .box{background:#0f172a;color:#fff;border-radius:12px;padding:16px;text-align:center}.cd .big{font-size:42px;font-weight:800;color:#fbbf24}.cd .mut{color:#cbd5e1}
.kofi{display:inline-block;background:#ff5e5b;color:#fff;padding:10px 18px;border-radius:10px;font-weight:700;text-decoration:none}"""
