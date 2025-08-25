from numpy.random import random
from sklearn.datasets import fetch_20newsgroups
import random

interesting_categories=['alt.atheism',
 'comp.graphics',
 'comp.os.ms-windows.misc',
 'comp.sys.ibm.pc.hardware',
 'comp.sys.mac.hardware',
 'comp.windows.x',
 'misc.forsale',
 'rec.autos',
 'rec.motorcycles',
 'rec.sport.baseball']

not_interesting_categories=['rec.sport.hockey',
 'sci.crypt',
 'sci.electronics',
 'sci.med',
 'sci.space',
 'soc.religion.christian',
 'talk.politics.guns',
 'talk.politics.mideast',
 'talk.politics.misc',
 'talk.religion.misc']

newsgroups_interesting=fetch_20newsgroups(subset='all',categories=interesting_categories)
newsgroups_not_interesting=fetch_20newsgroups(subset='all',categories=not_interesting_categories)
num_of_print = random.randint(0, 9550)
for i  in range(num_of_print, num_of_print+10):
    print(newsgroups_interesting.data[i])
    print("#########################")

for i  in range(num_of_print, num_of_print+10):
    print(newsgroups_not_interesting.data[i])
    print("#########################")