use std::{cmp::{max, min}, collections::{HashMap, HashSet, VecDeque}, io, path::PathBuf};

fn read_file(path: PathBuf) -> io::Result<Vec<(usize, usize)>> {
    let file = std::fs::read_to_string(path)?;
    let mut red_tiles = vec![];
    let max_x = 0;
    let max_y = 0;

    for line in file.lines() {
        let (left, right) = line.split_once(",").unwrap();
        let x = left.parse::<usize>().expect("Unable to parse usize");
        let y = right.parse::<usize>().expect("Unable to parse usize");
        red_tiles.push((x, y));
    }

    Ok(red_tiles)
}

fn solve_p1(corners: &Vec<(usize, usize)>) -> usize{
    let mut max_area= 0;
    for (idx, corner) in corners.iter().enumerate() {
        for corner_2 in corners[idx + 1..].iter() {
            let area= (corner.0.abs_diff(corner_2.0) + 1) * (corner.1.abs_diff(corner_2.1) + 1);
            if area > max_area {
                max_area = area;
                println!("{corner:?} {corner_2:?}");
            }
        }
    }
    max_area
}

fn map_of_edges(corners: &Vec<(usize, usize)>) -> HashSet<(usize, usize)> {
    let mut edges = HashSet::new();
    let mut corners_2: Vec<&(usize, usize)> = corners.iter().skip(1).collect();
    corners_2.push(corners.first().unwrap());
    for (c1, c2) in corners.iter().zip(corners_2) {
        if c1.0.eq(&c2.0) {
            for y in min(c1.1, c2.1)..=max(c1.1, c2.1) {
                edges.insert((c1.0, y));
            }
        } else {
            for x in min(c1.0, c2.0)..=max(c1.0, c2.0) {
                edges.insert((x, c1.1));
            }
        }
        // edges.insert(*c1);
    }

    edges
}

fn solve_p2(corners: Vec<(usize, usize)>, edges: &HashSet<(usize, usize)>) -> usize{
    let mut max_area= 0;
    for (idx, corner) in corners.iter().enumerate() {
        for corner_2 in corners[idx + 1..].iter() { 
            let top_left = (min(corner.0, corner_2.0), min(corner.1, corner_2.1));
            let top_right = (max(corner.0, corner_2.0), min(corner.1, corner_2.1));
            let bottom_left = (min(corner.0, corner_2.0), max(corner.1, corner_2.1));
            let bottom_right = (max(corner.0, corner_2.0), max(corner.1, corner_2.1));

            let mut num_edges = vec![];

            if !edges.contains(&top_left) {
                num_edges.push(edges.iter().filter(|(x, y)| *x<= top_left.0 && *y== top_left.1).count());
                num_edges.push(edges.iter().filter(|(x, y)| *x== top_left.0 && *y<= top_left.1).count());
            } else {
                num_edges.push(1);
            }
            if !edges.contains(&top_right) {
                num_edges.push(edges.iter().filter(|(x, y)| *x<= top_right.0 && *y== top_right.1).count());
                num_edges.push(edges.iter().filter(|(x, y)| *x== top_right.0 && *y<= top_right.1).count());
            } else {
                num_edges.push(1);
            }
            if !edges.contains(&bottom_left) {
                num_edges.push(edges.iter().filter(|(x, y)| *x<= bottom_left.0 && *y== bottom_left.1).count());
                num_edges.push(edges.iter().filter(|(x, y)| *x== bottom_left.0 && *y<= bottom_left.1).count());
            } else {
                num_edges.push(1);
            }
            if !edges.contains(&bottom_right) {
                num_edges.push(edges.iter().filter(|(x, y)| *x<= bottom_right.0 && *y== bottom_right.1).count());
                num_edges.push(edges.iter().filter(|(x, y)| *x== bottom_right.0 && *y<= bottom_right.1).count());
            } else {
                num_edges.push(1);
            }

            if num_edges.iter().all(|x| *x > 0 && *x % 2 != 0) {
                    // println!("{:?} {:?} {:?} {:?} {} {} {} {}", top_left, top_right, bottom_left, bottom_right, before_top_left_edges.len(), before_top_right_edges.len(), before_bottom_left_edges.len(), before_bottom_right_edges.len());

                   let area= (corner.0.abs_diff(corner_2.0) + 1) * (corner.1.abs_diff(corner_2.1) + 1);
                   if area > max_area {
                       max_area = area;
                       println!("{corner:?} {corner_2:?} {area}");
                    }
            }
        }
        if idx % 10 == 0 {
            println!("{idx}/{}", corners.len());
        }
    }
    println!("Max = {max_area}");
    max_area
}


fn main() -> io::Result<()> {
    let corners = read_file("input.txt".into())?;
    let max_area = solve_p1(&corners);
    println!("P1 = {max_area}"); // 4748826374
    let mut edges = map_of_edges(&corners);
    solve_p2(corners, &edges);
    Ok(())
}


// 1554370486 // Correct answer by cpp