"""Typing test implementation"""

from utils import *
from ucb import main, interact, trace
from datetime import datetime

HW_SOURCE_FILE = 'src/cats.py'

###########
# Phase 1 #
###########

#实现choose函数，根据给定的条件选择第k个满足条件的段落。
def choose(paragraphs, select, k):
    """Return the Kth paragraph from PARAGRAPHS for which SELECT called on the
    paragraph returns true. If there are fewer than K such paragraphs, return
    the empty string.

    >>> ps = ['short', 'really long', 'tiny']
    >>> s = lambda p: len(p) <= 5
    >>> choose(ps, s, 0)
    'short'
    >>> choose(ps, s, 1)
    'tiny'
    >>> choose(ps, s, 2)
    ''
    """
    # BEGIN PROBLEM 1
    "*** YOUR CODE HERE ***"
    '''
    count = 0
    for p in paragraphs:
        if select(p):
            if k == count:
                return p
        count += 1
    return ''
    '''
    #检查满足 select 条件的段落数量是否足够
    selected_paragraphs = [p for p in paragraphs if select(p)]
    if k < len(selected_paragraphs):
        return selected_paragraphs[k]
    else:
        return ''
    # END PROBLEM 1

#实现about函数，返回一个函数，用于判断段落中是否包含给定的关键词。
def about(topic):
    """Return a select function that returns whether a paragraph contains one
    of the words in TOPIC.

    >>> about_dogs = about(['dog', 'dogs', 'pup', 'puppy'])
    >>> choose(['Cute Dog!', 'That is a cat.', 'Nice pup!'], about_dogs, 0)
    'Cute Dog!'
    >>> choose(['Cute Dog!', 'That is a cat.', 'Nice pup.'], about_dogs, 1)
    'Nice pup.'
    >>> dogs = about(['dogs', 'hounds'])
    >>> dogs('"DOGS" stands for Department of Geophysical Science.')
    True
    >>> dogs("Do gs and ho unds don't count")
    False
    """
    assert all([lower(x) == x for x in topic]), 'topics should be lowercase.'
    # BEGIN PROBLEM 2
    "*** YOUR CODE HERE ***"
    def select(paragraph):
        words = split(remove_punctuation(paragraph))
        for word in words:
            if lower(word) in topic:
                return True
        return False
    return select
    # END PROBLEM 2

about_dogs = about(['dog', 'dogs', 'pup', 'puppy'])
print(choose(['Cute Dog!', 'That is a cat.', 'Nice pup!'], about_dogs, 1))


#实现accuracy函数，计算用户输入的段落与参考段落之间的准确率（以百分比表示）
def accuracy(typed, reference):
    """Return the accuracy (percentage of words typed correctly) of TYPED
    when compared to the prefix of REFERENCE that was typed.

    >>> accuracy('Cute Dog!', 'Cute Dog.')
    50.0
    >>> accuracy('A Cute Dog!', 'Cute Dog.')
    0.0
    >>> accuracy('cute Dog.', 'Cute Dog.')
    50.0
    >>> accuracy('Cute Dog. I say!', 'Cute Dog.')
    50.0
    >>> accuracy('Cute', 'Cute Dog.')
    100.0
    >>> accuracy('', 'Cute Dog.')
    0.0
    >>> accuracy("12345", "12345")
    100.0
    >>> accuracy("a  b  c  d", "b  a  c  d")
    50.0
    >>> accuracy("Cat", "cat")
    0.0
    >>> accuracy("cats.", "cats")
    0.0
    """
    #split("It's a lovely day, don't you think?")
    #["It's", 'a', 'lovely', 'day,', "don't", 'you', 'think?']
    typed_words = split(typed)
    reference_words = split(reference)
    # BEGIN PROBLEM 3
    "*** YOUR CODE HERE ***"
    j = 0
    cnt = 0
    len_typed = len(typed_words)
    len_reference = len(reference_words)
    if len_typed == 0:
        return 0.0
    if len_typed > len_reference:
        for i in range(len_reference):
            if typed_words[j] == reference_words[i]:
                cnt += 1
            j += 1
    else:
        for i in range(len_typed):
            if typed_words[i] == reference_words[j]:
                cnt += 1
            j += 1
    return round((cnt/len_typed)*100,1)
    # END PROBLEM 3

#实现wpm函数，根据用户输入的字符串和经过的时间计算每分钟输入的单词数（words per minute）
def wpm(typed, elapsed):
    """Return the words-per-minute (WPM) of the TYPED string.
    
    >>> wpm("12345", 3)
    20.0
    ##5/5=1 1/(3/60)=20.0
    >>> wpm("", 10)
    0.0
    >>> wpm("a b c", 20)
    3.0
    """
    assert elapsed > 0, 'Elapsed time must be positive'
    # BEGIN PROBLEM 4
    "*** YOUR CODE HERE ***"
    l = len(typed)
    a = l // 5 
    b = elapsed / 60
    if l == 0 or elapsed == 0:
        return 0.0
    else:
        return a/b

    # END PROBLEM 4

#实现autocorrect函数，根据用户输入的单词和有效单词列表，使用给定的差异函数和限制来自动纠正拼写错误
def autocorrect(user_word, valid_words, diff_function, limit):
    """Returns the element of VALID_WORDS that has the smallest difference
    from USER_WORD. Instead returns USER_WORD if that difference is greater
    than LIMIT.

    >>> abs_diff = lambda w1, w2, limit: abs(len(w2) - len(w1))
    >>> autocorrect("cul", ["culture", "cult", "cultivate"], abs_diff, 10)
    'cult'
    >>> autocorrect("cul", ["culture", "cult", "cultivate"], abs_diff, 0)
    'cul'
    >>> autocorrect("wor", ["worry", "car", "part"], abs_diff, 10)
    'car'
    """
    # BEGIN PROBLEM 5
    "*** YOUR CODE HERE ***"
    final_word = user_word
    min_diff = limit
    for word in valid_words:
        diff = diff_function(user_word, word, limit)
        if diff < min_diff:
            final_word = word
            min_diff = diff
        if min_diff == 0:
            break
    return final_word
    # END PROBLEM 5

#实现sphinx_swap函数，根据两个字符串之间的差异计算将起始字符串转换为目标字符串所需的最小操作数
def sphinx_swap(start, goal, limit):
    """A diff function for autocorrect that determines how many letters
    in START need to be substituted to create GOAL, then adds the difference in
    their lengths.

    >>> big_limit = 10
    >>> sphinx_swap("car", "cad", big_limit)
    1
    >>> sphinx_swap("this", "that", big_limit)
    2
    >>> sphinx_swap("one", "two", big_limit)
    3
    >>> sphinx_swap("awful", "awesome", 3) > 3
    True
    >>> sphinx_swap("awful", "awesome", 4) > 4
    True
    >>> from construct_check import check
    >>> # ban while or for loops
    >>> check(HW_SOURCE_FILE, 'missing_digits', ['While', 'For'])
    True
    """
    # BEGIN PROBLEM 6
    def sp(start,goal):
        if start == '' or goal == '':
            return 0
        elif start[0] == goal[0]:
            return sp(start[1:], goal[1:])
        else:
            return 1 + sp(start[1:], goal[1:])
    return sp(start,goal)+abs(len(start) - len(goal))
    # END PROBLEM 6

#实现feline_fixes函数，根据编辑操作的数量计算将起始字符串转换为目标字符串所需的最小操作数
def feline_fixes(start, goal, limit):
    """A diff function that computes the edit distance from START to GOAL.
    
    >>> big_limit = 10
    >>> feline_fixes("cats", "scat", big_limit)       # cats -> scats -> scat
    2
    >>> feline_fixes("purng", "purring", big_limit)   # purng -> purrng -> purring
    2
    >>> feline_fixes("ckiteus", "kittens", big_limit) # ckiteus -> kiteus -> kitteus -> kittens
    3
    >>> limit = 2
    >>> feline_fixes("ckiteus", "kittens", limit) > limit
    True
    >>> sphinx_swap("ckiteusabcdefghijklm", "kittensnopqrstuvwxyz", limit) > limit
    True
    """
    def fe(start, goal, limit):
    # 如果两个字符串相等，编辑次数为 0
        if start == goal:
            return 0
        if not start or not goal:
            return max(len(start), len(goal))
        if start[0] == goal[0]:
            return feline_fixes(start[1:], goal[1:], limit)
        add_diff = feline_fixes(start, goal[1:], limit - 1)
        remove_diff = feline_fixes(start[1:], goal, limit - 1)
        substitute_diff = feline_fixes(start[1:], goal[1:], limit - 1)
        return 1 + min(add_diff, remove_diff, substitute_diff)
    return fe(start,goal,limit)

def final_diff(start, goal, limit):
    """A diff function. If you implement this function, it will be used."""
    assert False, 'Remove this line to use your final_diff function'


###########
# Phase 3 #
###########

#实现report_progress函数，根据用户输入的单词和参考单词的进度报告进度，并将进度报告发送给多人游戏服务器
def report_progress(typed, prompt, id, send):
    """Send a report of your id and progress so far to the multiplayer server.
    >>> typed = ['I', 'have', 'begun']
    >>> prompt = ['I', 'have', 'begun', 'to', 'type']
    >>> print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
    >>> print_progress({'id': 1, 'progress': 0.6})
    ID: 1 Progress: 0.6
    >>> report_progress(typed, prompt, 1, print_progress) # print_progress is called on the report
    ID: 1 Progress: 0.6
    0.6
    >>> report_progress(['I', 'begun'], prompt, 2, print_progress)
    ID: 2 Progress: 0.2
    0.2
    >>> report_progress(['I', 'hve', 'begun', 'to', 'type'], prompt, 3, print_progress)
    ID: 3 Progress: 0.2
    0.2
    """
    # BEGIN PROBLEM 8
    "*** YOUR CODE HERE ***"
    #up to the first incorrect word, divided by the number of `prompt` words
    len_typed = len(typed)
    len_prompt = len(prompt)
    k = 0
    for i in range(len_typed):
        if typed[i] == prompt[i]:
            k += 1
        else:
            break
    progress = k / len_prompt
    send({'id': id,'progress': progress})
    return progress


    # END PROBLEM 8


def fastest_words_report(times_per_player, words):
    """Return a text description of the fastest words typed by each player."""
    game = time_per_word(times_per_player, words)
    fastest = fastest_words(game)
    report = ''
    for i in range(len(fastest)):
        words = ','.join(fastest[i])
        report += 'Player {} typed these fastest: {}\n'.format(i + 1, words)
    return report

#实现time_per_word函数，根据时间戳数据返回游戏数据结构，其中包含每个玩家输入每个单词所需的时间
def time_per_word(times_per_player, words):
    """Given timing data, return a game data abstraction, which contains a list
    of words and the amount of time each player took to type each word.

    Arguments:
        times_per_player: A list of lists of timestamps including the time
                          the player started typing, followed by the time
                          the player finished typing each word.
        words: a list of words, in the order they are typed.

    >>> p = [[1, 4, 6, 7], [0, 4, 6, 9]]           #len(p)==2
    >>> words = ['This', 'is', 'fun']
    >>> game = time_per_word(p, words)
    >>> all_words(game)                         #调用 all_words(game) 来获取游戏数据中的单词列表
    ['This', 'is', 'fun']
    >>> all_times(game)                         #调用 all_times(game) 来获取每个玩家输入每个单词的时间列表
    [[3, 2, 1], [4, 2, 3]]
    >>> p = [[0, 2, 3], [2, 4, 7]]
    >>> game = time_per_word(p, ['hello', 'world'])
    >>> word_at(game, 1)                        #使用 word_at(game, index) 函数获取特定索引处的单词
    'world'
    >>> all_times(game)                         
    [[2, 1], [2, 3]]
    >>> time(game, 0, 1)                        #time(game, player_index, word_index) 函数获取特定玩家和单词的时间
    1
    """
    # BEGIN PROBLEM 9
    "*** YOUR CODE HERE ***"
    times = []
    for i in range(len(times_per_player)):
        player_times = []
        for j in range(1, len(times_per_player[i])):
            player_times.append(times_per_player[i][j] - times_per_player[i][j-1])
        times.append(player_times)
    return game(words,times)
    # END PROBLEM 9

#实现fastest_words函数，根据给定的时间数据，确定每个玩家输入最快的单词
def fastest_words(game):
    """Return a list of lists of which words each player typed fastest.

    Arguments:
        game: a game data abstraction as returned by time_per_word.
    Returns:
        a list of lists containing which words each player typed fastest

    >>> p0 = [2, 2, 3]
    >>> p1 = [6, 1, 2]
    >>> fastest_words(game(['What', 'great', 'luck'], [p0, p1]))
    [['What'], ['great', 'luck']]
    >>> p0 = [2, 2, 3]
    >>> p1 = [6, 1, 3]
    >>> fastest_words(game(['What', 'great', 'luck'], [p0, p1]))  # with a tie, choose the first player
    [['What', 'luck'], ['great']]
    >>> p2 = [4, 3, 1]
    >>> fastest_words(game(['What', 'great', 'luck'], [p0, p1, p2]))
    [['What'], ['great'], ['luck']]
    """
    players = range(len(all_times(game)))  # An index for each player
    words = range(len(all_words(game)))    # An index for each word
    # BEGIN PROBLEM 10
    "*** YOUR CODE HERE ***"
    #调用 all_times(game) 来获取每个玩家输入每个单词的时间列表
    '''
    fastest = []
    all_times_list = all_times(game)
    for player in range(len(all_times_list)):
        player_fastest = []
        player_times = all_times_list[player]
        for word in range(len(player_times)):
            word_time = player_times[word]
            if all(word_time <= times[word] for times in all_times_list):
                player_fastest.append(word_at(game, word))
        fastest.append(player_fastest)
    return fastest
    '''

    num_players = len(game[1])
    num_words = len(game[0])
    fastest = [[] for _ in range(num_players)]
    for i in range(num_words):
        best_time = time(game, 0,i)
        best_location=0
        for j in range(num_players):
            time1 = time(game, j, i)
            if time1 < best_time:
                best_time = time1
                best_location=j
        fastest[best_location].append(word_at(game,i))
    return fastest
    # END PROBLEM 10



def game(words, times):
    """A data abstraction containing all words typed and their times."""
    assert all([type(w) == str for w in words]), 'words should be a list of strings'
    assert all([type(t) == list for t in times]), 'times should be a list of lists'
    assert all([isinstance(i, (int, float)) for t in times for i in t]), 'times lists should contain numbers'
    assert all([len(t) == len(words) for t in times]), 'There should be one word per time.'
    return [words, times]


def word_at(game, word_index):
    """A selector function that gets the word with index word_index"""
    assert 0 <= word_index < len(game[0]), "word_index out of range of words"
    return game[0][word_index]


def all_words(game):
    """A selector function for all the words in the game"""
    return game[0]


def all_times(game):
    """A selector function for all typing times for all players"""
    return game[1]


def time(game, player_num, word_index):
    """A selector function for the time it took player_num to type the word at word_index"""
    assert word_index < len(game[0]), "word_index out of range of words"
    assert player_num < len(game[1]), "player_num out of range of players"
    return game[1][player_num][word_index]


def game_string(game):
    """A helper function that takes in a game object and returns a string representation of it"""
    return "game(%s, %s)" % (game[0], game[1])

enable_multiplayer = False  # Change to True when you


##########################
# Command Line Interface #
##########################


def run_typing(topics):
    """Measure typing speed and accuracy on the command line."""
    paragraphs = lines_from_file('data/sample_paragraphs.txt')
    select = lambda p: True
    if topics:
        select = about(topics)
    i = 0
    while True:
        reference = choose(paragraphs, select, i)
        if not reference:
            print('No more paragraphs about', topics, 'are available.')
            return
        print('Type the following paragraph and then press enter/return.')
        print('If you only type part of it, you will be scored only on that part.\n')
        print(reference)
        print()

        start = datetime.now()
        typed = input()
        if not typed:
            print('Goodbye.')
            return
        print()

        elapsed = (datetime.now() - start).total_seconds()
        print("Nice work!")
        print('Words per minute:', wpm(typed, elapsed))
        print('Accuracy:        ', accuracy(typed, reference))

        print('\nPress enter/return for the next paragraph or type q to quit.')
        if input().strip() == 'q':
            return
        i += 1


@main
def run(*args):
    """Read in the command-line argument and calls corresponding functions."""
    import argparse
    parser = argparse.ArgumentParser(description="Typing Test")
    parser.add_argument('topic', help="Topic word", nargs='*')
    parser.add_argument('-t', help="Run typing test", action='store_true')

    args = parser.parse_args()
    if args.t:
        run_typing(args.topic)


