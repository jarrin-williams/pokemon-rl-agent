



def update_value(old_estimate, observed_return, learning_rate):

    prediction_error = observed_return - old_estimate
    new_estimate = old_estimate + learning_rate * prediction_error

    return new_estimate