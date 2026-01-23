use core::num;
use std::{clone, io, path::PathBuf};

#[derive(Debug, Clone)]
enum Op {
    Plus,
    Mul
}

#[derive(Debug)]
struct Column {
    data: Vec<usize>,
    op: Option<Op>
}
#[derive(Debug, Clone)]
struct Column_2 {
    data: Vec<Vec<Option<u8>>>,
    op: Option<Op>
}

fn read_file(path: PathBuf) -> io::Result<Vec<Column>> {
    let mut columns = vec![];
    let file = std::fs::read_to_string(path)?;
    let lines: Vec<(usize, &str)> = file.lines().enumerate().collect();
    for (idx, line) in lines.iter(){  
        for (column_idx, num) in line.split_ascii_whitespace().enumerate() {
            
            if *idx == 0 {
                let parsed_num = num.parse::<usize>().expect("unable to parse usize");
                columns.push(Column { data: vec![parsed_num], op: None });
            } else if *idx < lines.len() - 1 {
                let parsed_num = num.parse::<usize>().expect("unable to parse usize");
                columns[column_idx].data.push(parsed_num);
            } else {
                let op = match num {
                    "+" => Op::Plus,
                    "*" => Op::Mul,
                    _ => panic!("unknown operator"),
                };
                columns[column_idx].op = Some(op);
            }
        }
        
    }
    Ok(columns)
}


fn read_file_2(path: PathBuf, columns: &Vec<Column>) -> io::Result<(Vec<Vec<Vec<Option<u8>>>>)> {
    let num_columns = columns.len();
    let mut columns_2 = vec![];
    for i in 0..num_columns {
        columns_2.push(vec![]);            
    }
    let file = std::fs::read_to_string(path)?;
    let lines: Vec<(usize, &str)> = file.lines().enumerate().collect();
    for (idx, line) in lines[0..lines.len() - 1].iter(){
        let mut chars = line.chars();
        for (column_idx, column) in columns.iter().enumerate() {
            if let Some(op) = &column.op {
                let column_max = column.data.iter().max().unwrap();
                let num_digits = get_num_digits(*column_max);
                let mut digits = vec![];
                for i in 0..num_digits {
                    let c = chars.next().unwrap();
                    let digit = c.to_digit(10);
                    let num = match (digit, op) {
                        (None, Op::Plus) => None,
                        (None, Op::Mul) => None,
                        (Some(digit), Op::Plus) => Some(digit as u8),
                        (Some(digit), Op::Mul) => Some(digit as u8),
                    };
                    digits.push(num);
                }
                columns_2[column_idx].push(digits);
                println!("{column_idx}:{:?}", columns_2[column_idx]);   
                chars.next();
            }
        }
        
    }
    Ok(columns_2)
}

fn solve_p1(columns: &Vec<Column>) -> usize{
    let mut total_sum = 0usize;
    for column in columns {
        if let Some(op) = &column.op {
        let mut sum = match op {
            Op::Plus => 0,
            Op::Mul => 1,
        };
        for num in column.data.iter() {
                match op {
                    Op::Plus => {sum += num},
                    Op::Mul => {sum *= num},
                }
            }
            println!("{sum}");
            total_sum += sum;
        }
    }
    total_sum
}

fn get_num_digits(digit: usize) -> usize {
    let mut digit_cpy = digit.clone();
    let mut num_digits = 0;
    loop {
        digit_cpy /= 10;
        num_digits += 1;
        if digit_cpy <= 0 {
            break;
        }
    }
    num_digits
}

fn solve_p2(columns_2: Vec<Vec<Vec<Option<u8>>>>, columns: Vec<Column>) -> usize{
    let mut total_sum = 0usize;
    for (idx, column) in columns.iter().enumerate() {
        if let Some(op) = &column.op {
            let mut column_max= column.data.iter().max().unwrap().clone();
            let column_max_copy = column_max.clone();
            let mut num_digits = get_num_digits(column_max);
            let mut sum = match op {
                Op::Plus => 0,
                Op::Mul => 1,
            };
            for i in 0..num_digits {
                println!("{:?}", columns_2[idx]);
                let mut column_digit: usize = 0;
                for (idx, column_2) in columns_2[idx].iter().enumerate() {
                    let digit = column_2[i];
                    if digit.is_some() {
                        let digit = digit.unwrap();
                        column_digit = column_digit * 10 + digit as usize;
                    }
                }
                println!("{column_digit}");
                match op {
                    Op::Plus => {sum += column_digit as usize},
                    Op::Mul => {sum *= column_digit as usize},
                }
            }
            println!("{sum}");
            total_sum += sum;
        }
    }
    total_sum
}


fn main() -> io::Result<()>{
    let columns = read_file("input.txt".into())?;
    let p1 = solve_p1(&columns);
    println!("Part 1 {p1}");
    let columns_2 = read_file_2("input.txt".into(), &columns)?;
    let p2 = solve_p2(columns_2, columns);
    println!("Part 2 {p2}");
    Ok(())
}
