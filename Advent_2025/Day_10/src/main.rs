use std::{cmp::Ordering, io::Write, path::PathBuf};
use itertools::{Itertools, Permutations};
use z3::{Optimize, Solver, ast::Int};

#[derive(Debug, Clone, Copy)]
struct MachineState {
    should_be_on: bool,
    is_on: bool
}

impl MachineState {
    fn is_correct(&self) -> bool {
        self.should_be_on == self.is_on
    }
}

type Button = Vec<usize>;

#[derive(Debug)]
struct Machine {
    state: Vec<MachineState>,
    buttons: Vec<Button>,
    joltage: Vec<usize>
}

fn print_state(states: &Vec<MachineState>) {
    print!("[");
    for state in states {
        if state.should_be_on {
            print!("#");
        } else {
            print!(".");
        }
    }
    print!("]");

    print!(" : ");

    print!("[");
    for state in states {
        if state.is_on {
            print!("#");
        } else {
            print!(".");
        }
    }
    print!("]\n");
    std::io::stdout().flush().unwrap();
}


fn is_correct(states: &Vec<MachineState>) -> bool {
    states.iter().all(|x| x.is_correct())
}

fn apply_buttons(buttons: &Vec<&Button>, states: &Vec<MachineState>) -> Vec<MachineState> {
    let mut new_states = states.clone();
    for button in buttons {
        for idx in *button {
            new_states[*idx].is_on = !new_states[*idx].is_on;
        }
    }
    new_states
}   


fn read_input(path: PathBuf) -> Vec<Machine> {
    let file = std::fs::read_to_string(path).expect("Unable to open file");
    let mut machines = vec![];
    for line in file.lines() {
        let mut machine = Machine{ state: vec![], buttons: vec![], joltage: vec![] };
        for info in line.split(" ") {
            if info.starts_with("[") {
                for c in info[1..info.len() - 1].chars() {
                    let state = match c {
                        '#' => MachineState{ should_be_on: true, is_on: false },
                        '.' => MachineState{ should_be_on: false, is_on: false },
                        _ => panic!("This shouldn't happen")
                    };
                    machine.state.push(state);
                }
            } else if info.starts_with("(") {
                let mut btn = Button::new();
                for c in info[1..info.len() - 1].split(",") {
                    let idx= c.parse::<usize>().unwrap();
                    btn.push(idx);
                }
                machine.buttons.push(btn);
            } else if info.starts_with("{") {
                let mut jltg = vec![];
                for c in info[1..info.len() - 1].split(",") {
                    let idx= c.parse::<usize>().unwrap();
                    jltg.push(idx);
                }
                machine.joltage = jltg;
            }
        }
        machines.push(machine);
    }
    machines
}

fn solve_p1(machines: &Vec<Machine>) -> usize {
    let mut sum: usize = 0;
    let mut max_k = 0;
    for machine in machines {
        if is_correct(&machine.state) {
            continue;
        }
        let mut k = 1; 
        'outer: loop {
            for perm in machine.buttons.iter().combinations_with_replacement(k) {
                
                let new_state = apply_buttons(&perm, &machine.state);
                
                // println!("{perm:?} Original {:?} After {:?}", machine.state, new_state);
                // print_state(&new_state);

                if is_correct(&new_state) {
                    print_state(&new_state);
                    sum += k;
                    if k > max_k {
                        max_k = k;
                    }
                    break 'outer;                
                }
            }
            k += 1;
        }
    }
    sum
}


fn construct_num_presses(buttons: &Vec<&Button>, size: usize) -> Vec<usize> {
    let mut num_presses = vec![0usize; size];
    for button in buttons {
        for idx in *button {
            num_presses[*idx] += 1;
        }
    }
    num_presses
}

fn equal_presses(buttons: &Vec<&Button>, joltages: &Vec<usize>) -> bool {
    let num_presses = construct_num_presses(buttons, joltages.len());


    // println!("{buttons:?} {num_presses:?} {joltages:?}");
    if num_presses.iter().all(|x| *x > 0) {
        let divisor = *joltages.first().unwrap() as f64 / *num_presses.first().unwrap() as f64;
        let mut divisable = true;
        for (a, b) in num_presses.iter().zip(joltages) {
            if (*a as f64 / *b as f64) != divisor {
                divisable = false;
                break;
            }
        }
        if divisable {
            println!("Can be divided by {divisor}");
        }
    }
    
    num_presses == *joltages
}


// Inspired by https://github.com/icub3d/advent-of-code/blob/main/aoc_2025/src/bin/day10.rs, used as a learning material for z3
fn solve_p2(machines: &Vec<Machine>) -> usize {
    let mut sum = 0;
    for machine in machines {
        let optimizer = Optimize::new();
        let zero = Int::from_i64(0);

        let mut joltages = machine.joltage.iter().map(|_| Int::from_i64(0)).collect::<Vec<_>>();
        let buttons = machine.buttons.iter().enumerate().map(|(i, button)| {
            let var = Int::fresh_const(&format!("button-{}", i));
            optimizer.assert(&var.ge(&zero));

            button.iter().for_each(|index| {
                joltages[*index] = &joltages[*index] + &var;
            });
            var
        }).collect::<Vec<_>>();

        joltages.iter().enumerate().for_each(|(i, joltage)| {
            optimizer.assert(&joltage.eq(Int::from_i64(machine.joltage[i] as i64)));
        });

        let total_presses = buttons.iter().fold(Int::from_i64(0), |acc, x| acc + x);
        optimizer.minimize(&total_presses);


        let num = match optimizer.check(&[]) {
            z3::SatResult::Sat => optimizer
                .get_model()
                .unwrap()
                .eval(&total_presses, true)
                .unwrap()
                .as_i64()
                .unwrap() as usize,
            _ => unreachable!(),
        };
        sum += num;
    }

    sum
}


fn main() {

    let machines = read_input("input.txt".into());
    // let p1 = solve_p1(&machines);
    let p2 = solve_p2(&machines);
    // println!("Part 1 {p1}");
    println!("Part 2 {p2}");

}
