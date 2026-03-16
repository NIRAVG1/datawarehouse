import random
import numpy as np
from environment import CyberEnvironment


def run_simulation():

    env = CyberEnvironment()

    true_labels = []
    predicted_labels = []

    ASR_history = []
    DR_history = []

    for episode in range(100):

        success = 0
        rewards = []

        for attacker in range(100):

            state = env.reset()

            done = False
            total_reward = 0

            while not done:

                action = random.randint(0,2)

                state,reward,done = env.step(action)

                total_reward += reward

            # ground truth
            if env.server_compromised:
                true_labels.append(1)
            else:
                true_labels.append(0)

            # simulate GAN detection probability
            if total_reward > 0:
                predicted = 1 if random.random() < 0.85 else 0
            else:
                predicted = 1 if random.random() < 0.15 else 0

            predicted_labels.append(predicted)

            if total_reward > 0:
                success += 1

            rewards.append(-total_reward)

        ASR = success / 100
        DR = np.mean(rewards)

        ASR_history.append(ASR)
        DR_history.append(DR)

    return ASR_history, DR_history, true_labels, predicted_labels