import nn
import time


# **************
#  Question 1 
# **************
class PerceptronModel(object):
    def __init__(self, dimensions):
        """
        Initialize a new Perceptron instance.

        A perceptron classifies data points as either belonging to a particular
        class (+1) or not (-1). `dimensions` is the dimensionality of the data.
        For example, dimensions=2 would mean that the perceptron must classify
        2D points.
        """
        self.w = nn.Parameter(1, dimensions)

    def get_weights(self):
        """
        Return a Parameter instance with the current weights of the perceptron.
        """
        return self.w

    def run(self, x):
        """
        Calculates the score assigned by the perceptron to a data point x.

        Inputs:
            x: a node with shape (1 x dimensions)
        Returns: a node containing a single number (the score)
        """
        "*** YOUR CODE HERE ***"
        #dot product between input and weights
        return nn.DotProduct(x,self.w)

    def get_prediction(self, x):
        """
        Calculates the predicted class for a single data point `x`.

        Returns: 1 or -1
        """
        "*** YOUR CODE HERE ***"
        dotProd = nn.as_scalar(self.run(x))
        if dotProd >= 0:
            return 1
        else:
            return -1

    def train(self, dataset):
        """
        Train the perceptron until convergence.
        """
        "*** YOUR CODE HERE ***"
        batchSize = 1
        notFinished = True
        while notFinished:
            notFinished = False
            for x, y in dataset.iterate_once(batchSize):
                predict = self.get_prediction(x)
                actual = nn.as_scalar(y)
                if predict != actual:
                    self.w.update(x, actual)
                    notFinished = True
                
                
# **************
#  Question 2 
# **************
class RegressionModel(object):
    """
    A neural network model for approximating a function that maps from real
    numbers to real numbers. The network should be sufficiently large to be able
    to approximate sin(x) on the interval [-2pi, 2pi] to reasonable precision.
    """
    def __init__(self):
        # Initialize your model parameters here
        "*** YOUR CODE HERE ***"

        self.w0 = nn.Parameter(1, 100)
        self.b0 = nn.Parameter(1, 100)
        self.w1 = nn.Parameter(100, 50)
        self.b1 = nn.Parameter(1, 50)
        self.w2 = nn.Parameter(50, 1)
        self.b2 = nn.Parameter(1, 1)
        self.parameters = [self.w0, self.b0,  self.w1, self.b1, self.w2, self.b2]
        self.learnRate = -0.02

    def run(self, x):
        """
        Runs the model for a batch of examples.

        Inputs:
            x: a node with shape (batch_size x 1)
        Returns:
            A node with shape (batch_size x 1) containing predicted y-values
        """
        "*** YOUR CODE HERE ***"
        layer0 = nn.ReLU(nn.AddBias(nn.Linear(x, self.w0), self.b0))
        layer1 = nn.ReLU(nn.AddBias(nn.Linear(layer0, self.w1),self.b1))
        layer2 = nn.AddBias(nn.Linear(layer1, self.w2),self.b2)
        return layer2

    def get_loss(self, x, y):
        """
        Computes the loss for a batch of examples.

        Inputs:
            x: a node with shape (batch_size x 1)
            y: a node with shape (batch_size x 1), containing the true y-values
                to be used for training
        Returns: a loss node
        """
        "*** YOUR CODE HERE ***"
        yPrediction = self.run(x)
        sqLoss = nn.SquareLoss(yPrediction, y)
        return sqLoss


    def train(self, dataset):
        """
        Trains the model.
        """
        "*** YOUR CODE HERE ***"
        batchSize = 4
        notAcceptable = True
        while notAcceptable:
            for x,y in dataset.iterate_once(batchSize):
                trainLoss = self.get_loss(x, y) #get the loss
                trainGradients = nn.gradients(trainLoss, self.parameters)
                #update parameters
                self.w0.update(trainGradients[0], self.learnRate)
                self.b0.update(trainGradients[1], self.learnRate)
                self.w1.update(trainGradients[2], self.learnRate)
                self.b1.update(trainGradients[3], self.learnRate)
                self.w2.update(trainGradients[4], self.learnRate)
                self.b2.update(trainGradients[5], self.learnRate)
            if nn.as_scalar(trainLoss) <= 0.01:
                notAcceptable = False


# **************
#  Question 3 
# **************
class DigitClassificationModel(object):
    """
    A model for handwritten digit classification using the MNIST dataset.

    Each handwritten digit is a 28x28 pixel grayscale image, which is flattened
    into a 784-dimensional vector for the purposes of this model. Each entry in
    the vector is a floating point number between 0 and 1.

    The goal is to sort each digit into one of 10 classes (number 0 through 9).

    (See RegressionModel for more information about the APIs of different
    methods here. We recommend that you implement the RegressionModel before
    working on this part of the project.)
    """
    def __init__(self):
        # Initialize your model parameters here
        "*** YOUR CODE HERE ***"
        self.w0 = nn.Parameter(784, 250)
        self.b0 = nn.Parameter(1, 250)
        self.w1 = nn.Parameter(250, 150)
        self.b1 = nn.Parameter(1, 150)
        self.w2 = nn.Parameter(150, 75)
        self.b2 = nn.Parameter(1, 75)
        self.w3 = nn.Parameter(75, 40)
        self.b3 = nn.Parameter(1, 40)
        self.w4 = nn.Parameter(40, 10)
        self.b4 = nn.Parameter(1, 10)
        self.parameters = [self.w0, self.b0,  self.w1, self.b1, self.w2, self.b2, self.w3, self.b3, self.w4, self.b4]
        self.learnRate = -0.15

    def run(self, x):
        """
        Runs the model for a batch of examples.

        Your model should predict a node with shape (batch_size x 10),
        containing scores. Higher scores correspond to greater probability of
        the image belonging to a particular class.

        Inputs:
            x: a node with shape (batch_size x 784)
        Output:
            A node with shape (batch_size x 10) containing predicted scores
                (also called logits)
        """
        "*** YOUR CODE HERE ***"
        layer0 = nn.ReLU(nn.AddBias(nn.Linear(x, self.w0), self.b0))
        layer1 = nn.ReLU(nn.AddBias(nn.Linear(layer0, self.w1),self.b1))
        layer2 = nn.ReLU(nn.AddBias(nn.Linear(layer1, self.w2),self.b2))
        layer3 = nn.ReLU(nn.AddBias(nn.Linear(layer2, self.w3),self.b3))
        layer4 = nn.AddBias(nn.Linear(layer3, self.w4),self.b4)
        #no relu for the final one
        return layer4


    def get_loss(self, x, y):
        """
        Computes the loss for a batch of examples.

        The correct labels `y` are represented as a node with shape
        (batch_size x 10). Each row is a one-hot vector encoding the correct
        digit class (0-9).

        Inputs:
            x: a node with shape (batch_size x 784)
            y: a node with shape (batch_size x 10)
        Returns: a loss node
        """
        "*** YOUR CODE HERE ***"
        yPrediction = self.run(x) #gets predicion for y
        sqLoss = nn.SoftmaxLoss(yPrediction, y)
        return sqLoss 


    def train(self, dataset):
        """
        Trains the model.
        """
        "*** YOUR CODE HERE ***"
        batchSize = 120
        notAcceptable = True
        while notAcceptable:
            for x,y in dataset.iterate_once(batchSize):
                trainLoss = self.get_loss(x, y) #get the loss
                trainGradients = nn.gradients(trainLoss, self.parameters)
                #update parameters
                self.w0.update(trainGradients[0], self.learnRate)
                self.b0.update(trainGradients[1], self.learnRate)
                self.w1.update(trainGradients[2], self.learnRate)
                self.b1.update(trainGradients[3], self.learnRate)
                self.w2.update(trainGradients[4], self.learnRate)
                self.b2.update(trainGradients[5], self.learnRate)
                self.w3.update(trainGradients[6], self.learnRate)
                self.b3.update(trainGradients[7], self.learnRate)
                self.w4.update(trainGradients[8], self.learnRate)
                self.b4.update(trainGradients[9], self.learnRate)
            if dataset.get_validation_accuracy() >= 0.98:
                break
                
# **************
#  Question 4 
# **************
class LanguageIDModel(object):
    """
    A model for language identification at a single-word granularity.

    (See RegressionModel for more information about the APIs of different
    methods here. We recommend that you implement the RegressionModel before
    working on this part of the project.)
    """
    def __init__(self):
        # Our dataset contains words from five different languages, and the
        # combined alphabets of the five languages contain a total of 47 unique
        # characters.
        # You can refer to self.num_chars or len(self.languages) in your code
        self.num_chars = 47
        self.languages = ["English", "Spanish", "Finnish", "Dutch", "Polish"]

        # Initialize your model parameters here
        "*** YOUR CODE HERE ***"
        self.b0 = nn.Parameter(1, 250)
        self.w0 = nn.Parameter(self.num_chars, 250)
        self.whidden = nn.Parameter(250, 250)
        self.wx = nn.Parameter(self.num_chars, 250)
        self.b1 = nn.Parameter(1, 250)
        self.b2 = nn.Parameter(1, len(self.languages))
        self.w2 = nn.Parameter(250, len(self.languages))
        self.parameters = [self.b0, self.w0, self.whidden, self.wx, self.b1, self.b2, self.w2]
        self.learnRate = -0.15

    def run(self, xs):
        """
        Runs the model for a batch of examples.

        Although words have different lengths, our data processing guarantees
        that within a single batch, all words will be of the same length (L).

        Here `xs` will be a list of length L. Each element of `xs` will be a
        node with shape (batch_size x self.num_chars), where every row in the
        array is a one-hot vector encoding of a character. For example, if we
        have a batch of 8 three-letter words where the last word is "cat", then
        xs[1] will be a node that contains a 1 at position (7, 0). Here the
        index 7 reflects the fact that "cat" is the last word in the batch, and
        the index 0 reflects the fact that the letter "a" is the inital (0th)
        letter of our combined alphabet for this task.

        Your model should use a Recurrent Neural Network to summarize the list
        `xs` into a single node of shape (batch_size x hidden_size), for your
        choice of hidden_size. It should then calculate a node of shape
        (batch_size x 5) containing scores, where higher scores correspond to
        greater probability of the word originating from a particular language.

        Inputs:
            xs: a list with L elements (one per character), where each element
                is a node with shape (batch_size x self.num_chars)
        Returns:
            A node with shape (batch_size x 5) containing predicted scores
                (also called logits)
        """
        "*** YOUR CODE HERE ***"
        linearPart = nn.Linear(xs[0], self.w0)
        biasPart = nn.AddBias(linearPart, self.b0)
        layer = nn.ReLU(biasPart)
        for char in xs[1:]:
             linear1 = nn.Linear(char, self.wx)
             linear2 = nn.Linear(layer, self.whidden)
             linSum = nn.Add(linear1, linear2)
             layer = nn.ReLU(nn.AddBias(linSum, self.b1))
        retLinear = nn.Linear(layer, self.w2)
        retVal = nn.AddBias(retLinear, self.b2)
        return retVal 

    def get_loss(self, xs, y):
        """
        Computes the loss for a batch of examples.

        The correct labels `y` are represented as a node with shape
        (batch_size x 5). Each row is a one-hot vector encoding the correct
        language.

        Inputs:
            xs: a list with L elements (one per character), where each element
                is a node with shape (batch_size x self.num_chars)
            y: a node with shape (batch_size x 5)
        Returns: a loss node
        """
        "*** YOUR CODE HERE ***"
        yPrediction = self.run(xs) #gets predicion for y
        sqLoss = nn.SoftmaxLoss(yPrediction, y)
        return sqLoss 


    def train(self, dataset):
        """
        Trains the model.
        """
        "*** YOUR CODE HERE ***"
        batchSize = 120
        notAcceptable = True
        while notAcceptable:
            for x,y in dataset.iterate_once(batchSize):
                trainLoss = self.get_loss(x, y) #get the loss
                trainGradients = nn.gradients(trainLoss, self.parameters)
                #update parameters
                self.b0.update(trainGradients[0], self.learnRate)
                self.w0.update(trainGradients[1], self.learnRate)
                self.whidden.update(trainGradients[2], self.learnRate)
                self.wx.update(trainGradients[3], self.learnRate)
                self.b1.update(trainGradients[4], self.learnRate)
                self.b2.update(trainGradients[5], self.learnRate)
                self.w2.update(trainGradients[6], self.learnRate)
            if dataset.get_validation_accuracy() > 0.88:
                break        

        