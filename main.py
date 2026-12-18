# from process_data import ...
import numpy as np

# We will use the ReLU (rectified linear unit) function over the sigmoid
# This is because it is often prefered in modern day research
# ReLU is defined as: ReLU(a) = max(0, a) either off or identity

# I will try to use linear algebra indluding matrix multiplication etc within numpy
# This should further improve efficiency

"""
# Initially, I thought of creating a neuron class but this would get in the way of
# linear algebra techniques that require matrices and vectors and avoids creating hundreds of python objects

class Neuron:
    def __init__(self, bias, weights, inputs):
        # For each input, we also have a corresponding weight
        # This changes the strength and direction of each signal 

        # The neuron also has one bias, which acts like the y-intercept
        # Changes the threshold of when a neuron activates

        self.bias = bias
        self.weights = weights
        self.inputs = inputs

"""

#Represents a fully connected layer of neurons
class DenseLayer:
    def __init__(self, input_size, output_size):
        self.input_size = input_size
        self.output_size = output_size

        # There should be a weight for every input for every neuron
        # Creates a matrix of shape number of neurons in previous layer x number of neurons in this layer
        self.weights = np.random.randn(input_size, output_size)
        self.biases = np.zeros(output_size)

        # Stores inputs recieved during foward propogation needed later for backpropogation
        self.inputs = None
        self.ouputs = None

        # Stores the calculated gradients for each weight and  bias during backpropogation
        self.weight_gradients = None
        self.bias_gradients = None

    def forward(self, inputs):
        # Foward propogation
        # Z = XW + b where X is the input data, W is the weights matrix and b is the bias vector
        self.inputs = inputs
        self.outputs = np.add(np.matmul(self.inputs, self.weights), self.biases)

        return self.outputs

    def backward(self):
        pass

    def initialise_weights(self):
        pass
    
class ReLU:
    def __init__(self):
        self.inputs = None
        self.outputs = None

    def foward(self, inputs):
        self.inputs = inputs
        self.outputs = np.maximum(0, self.inputs)
        return self.outputs

    def backward(self, gradients):
        relu_derivative = (self.inputs > 0).astype(float)
        return gradients * relu_derivative

class Softmax:
    def foward(self):
        pass

    def backward(self):
        pass

class CrossEntropyLoss:
    def foward(self):
        pass

    def backward(self):
        pass

class GradientDescent:
    def __init__(self):
        pass

    def update(self):
        pass


class NeuralNetwork:
    def __init__(self):
        pass

    def add_layer(self):
        pass

    def foward(self):
        pass

    def backward(self):
        pass

    def train(self):
        pass

    def predict(self):
        pass

    def evaluate(self):
        pass

    def save_model(self):
        pass

    def load_model(self):
        pass