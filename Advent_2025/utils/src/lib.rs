use std::{io, path::PathBuf, str::FromStr};

pub enum GridTileError {
    UnknownType
}

pub enum NeigboursType {
    Adjacent4,
    Adjacent8
}

pub struct Grid<T> {
    grid: Vec<Vec<T>>
}

impl<T> Grid <T> {
    pub fn new() -> Grid<T> {
        Grid { grid: vec![] }
    }

    pub fn at(&self, row: usize, col: usize) -> &T {
        &self.grid[row][col]
    }

    pub fn set_at(&mut self, row: usize, col: usize, val: T) {
        self.grid[row][col] = val
    }
    
    pub fn add_row(&mut self, row: Vec<T>) {
        self.grid.push(row);
    }

    pub fn is_valid_pos(&self, row: i64, col: i64) -> bool{
        row >= 0 && row < self.rows() as i64 && col >= 0 && col < self.cols() as i64
    }

    pub fn rows(&self) -> usize {
        self.grid.len()
    }

    pub fn cols(&self) -> usize {
        self.grid.first().unwrap().len()
    }

    pub fn neighbours(&self, row: usize, col: usize, which: NeigboursType) -> Vec<&T> {
        let mut adjacent = vec![];
        match which {
            NeigboursType::Adjacent4 => {
                let adj_positions = [(1, 0), (-1, 0), (0, 1), (0, -1)];
                for (dx, dy) in adj_positions {
                    let (new_row, new_col) = (row as i64 + dy, col as i64 + dx); 
                    if self.is_valid_pos(new_row, new_col) {
                        adjacent.push(self.at(new_row as usize, new_col as usize));
                    }
                }
            },
            NeigboursType::Adjacent8 => {
                for dy in -1..=1 {
                    for dx in -1..=1 {
                        if dx == 0 && dy == 0 {
                            continue;
                        }
                        let (new_row, new_col) = (row as i64 + dy, col as i64 + dx); 
                        if self.is_valid_pos(new_row, new_col) {
                            adjacent.push(self.at(new_row as usize, new_col as usize));
                        }   
                    } 
                }
            },
        }

        adjacent
    }
}

impl<T: FromStr> Grid<T> {
    pub fn load(&mut self, path: PathBuf) -> io::Result<()> {
        let file = std::fs::read_to_string(path)?;

        for line in file.lines() {
            let mut row = vec![];
            for char in line.chars() {
                let s = char.to_string();
                if let Ok(tile) = T::from_str(&s) {
                    row.push(tile);
                } else {
                    println!("Unable to parse Gridtile from {char}");
                }
            }
            self.add_row(row);
        }

        Ok(())
    }
}

impl<T: ToString> Grid<T> {
    pub fn print(&self) {
        for y in 0..self.rows() {
            for x in 0..self.cols() {
                print!("{}", self.at(y, x).to_string());
            }
            println!("");
        }
    }
}


#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn it_works() {
        let result = add(2, 2);
        assert_eq!(result, 4);
    }
}
