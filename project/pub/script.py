from numpy.random import random
from sklearn.datasets import fetch_20newsgroups
import random
class Data:
    def __init__(self):
        self.num_of_print = random.randint(0, 9550)
        self.interesting_categories=['alt.atheism',
                                     'comp.graphics',
                                     'comp.os.ms-windows.misc',
                                     'comp.sys.ibm.pc.hardware',
                                     'comp.sys.mac.hardware',
                                     'comp.windows.x',
                                     'misc.forsale',
                                     'rec.autos',
                                     'rec.motorcycles',
                                     'rec.sport.baseball']

        self.not_interesting_categories=['rec.sport.hockey',
                                         'sci.crypt',
                                         'sci.electronics',
                                         'sci.med',
                                         'sci.space',
                                         'soc.religion.christian',
                                         'talk.politics.guns',
                                         'talk.politics.mideast',
                                         'talk.politics.misc',
                                         'talk.religion.misc']

        self.newsgroups_interesting=fetch_20newsgroups(subset='all',categories=self.interesting_categories)
        self.newsgroups_not_interesting=fetch_20newsgroups(subset='all',categories=self.not_interesting_categories)

    def get_interesting(self):
        for i  in range(self.num_of_print, self.num_of_print+10):
            return newsgroups_interesting.data[i]


    def get_not_interesting(self):
        for i  in range(self.num_of_print, self.num_of_print+10):
            return newsgroups_not_interesting.data[i]
