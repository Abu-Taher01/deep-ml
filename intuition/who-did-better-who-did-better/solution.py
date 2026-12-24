import numpy as np
def standout(score, class_scores):
    return (score-np.mean(class_scores))/np.std(class_scores)
