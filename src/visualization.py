#Purpose: show results visually

#A. Imports

import matplotlib.pyplot as plt
from analysis import get_analysis_results


#B. Get results

service_analysis, price_analysis, city_analysis = get_analysis_results()


#C. Services plot

service_analysis.plot(
    x="has_other_services",
    y="rating",
    kind="bar",
    title="Average Rating by Services",
    legend=False
)
plt.tight_layout()
plt.savefig("../outputs/services_vs_rating.png")
plt.close()


#D. Price plot

price_analysis.plot(
    x="price",
    y="rating",
    kind="bar",
    title="Average Rating by Price",
    legend=False
)
plt.tight_layout()
plt.savefig("../outputs/price_vs_rating.png")
plt.close()


#E. City plot

city_analysis.plot(
    x="city_clean",
    y="rating",
    kind="bar",
    title="Average Rating by City",
    legend=False
)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../outputs/city_vs_rating.png")
plt.close()


