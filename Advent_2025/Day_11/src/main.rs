use std::{collections::HashMap, path::PathBuf};

fn parse_input(path: PathBuf) -> HashMap<String, Vec<String>> {
    let file = std::fs::read_to_string(path).expect("Unable to read this file");
    let mut connections: HashMap<String, Vec<String>> = HashMap::new();

    for line in file.lines() {
        let (origin, dst) = line.split_once(":").unwrap();
        for dst_name in dst.split_ascii_whitespace() {
            connections.entry(origin.to_string())
                       .and_modify(|neighbours| neighbours.push(dst_name.to_string()))
                       .or_insert(vec![dst_name.to_string()]);
        }

    }

    connections
}

fn dfs(connections: &HashMap<String, Vec<String>>, start: &String, end: &String, visited: &mut Vec<String>, node_to_end: &mut HashMap<String, usize>) -> usize {
    if visited.contains(start) {
        return 0;
    }
    if start == end {
        // if visited.contains(&"dac".to_string()) && visited.contains(&"fft".to_string()) {
        //     return 1;
        // } else {
        //     return 0;
        // }
        return 1;
    }
    visited.push(start.clone());
    let mut sum = 0;
    if connections.contains_key(start) {
        for neighbour in connections.get(start).unwrap() {        
            if node_to_end.contains_key(neighbour) {
                sum += node_to_end.get(neighbour).unwrap();
            } else {
                let paths = dfs(connections, neighbour, end, visited, node_to_end);
                node_to_end.insert(neighbour.clone(), paths);
                sum += paths;    
            }
        }
    }
    visited.pop();

    sum
}



fn main() {
    let connections = parse_input("input.txt".into());
    let mut visited = vec![];
    let sum_p1 = 0;
    let mut node_to_end: HashMap<String, usize> = HashMap::new();
    let sum_p1= dfs(&connections, &"you".to_string(), &"out".to_string(), &mut visited, &mut node_to_end);
    println!("Part 1 {sum_p1}");
    let mut sum_p2 = 1;
    let paths = [("svr", "fft"), ("fft", "dac"), ("dac", "out")];
    for (start, end) in paths {
        let mut node_to_end: HashMap<String, usize> = HashMap::new();
        sum_p2 *= dfs(&connections, &start.to_string(), &end.to_string(), &mut visited, &mut node_to_end);
    }
    println!("Part 2 {sum_p2}");
}

// use std::collections::{HashMap, HashSet};
// use std::path::{self, PathBuf};

// fn parse_input(path: PathBuf) -> HashMap<String, Vec<String>> {
//     let file = std::fs::read_to_string(path).expect("Unable to read this file");
//     let mut connections: HashMap<String, Vec<String>> = HashMap::new();

//     for line in file.lines() {
//         if let Some((origin, dst)) = line.split_once(":") {
//             for dst_name in dst.split_ascii_whitespace() {
//                 // Add forward connection
//                 connections.entry(origin.to_string())
//                            .or_default()
//                            .push(dst_name.to_string());
                
//                 // IMPORTANT: If your graph is undirected (bidirectional), 
//                 // you must uncomment the lines below:
//                 /* connections.entry(dst_name.to_string())
//                            .or_default()
//                            .push(origin.to_string());
//                 */
//             }
//         }
//     }
//     connections
// }

// // Optimized DFS to find all paths passing through specific nodes
// fn dfs_constrained(
//     connections: &HashMap<String, Vec<String>>,
//     current: &String,
//     end: &String,
//     visited: &mut Vec<String>,     // Acts as both path history and visited set
//     node_to_end: &mut HashMap<String, usize>,
//     required: &HashSet<String>,    // The set of nodes we MUST visit {dac, fft}
//     found_count: &mut usize        // How many required nodes we have currently in our path
// ) -> usize {
//     // 1. Cycle Check (Simple Path restriction)
//     // Note: For huge graphs, use a separate HashSet for O(1) lookups here.
//     if visited.contains(current) {
//         return 0;
//     }

//     // 2. Update State
//     visited.push(current.clone());
//     let is_requirement = required.contains(current);
//     if is_requirement {
//         *found_count += 1;
//     }

//     let mut paths_found = 0;

//     // 3. Check Goal
//     if current == end {
//         // Only count this path if we have found ALL required nodes
//         if *found_count == required.len() {
//             println!("Found valid path: {:?}", visited);
//             paths_found = 1;
//         }
//     } else if let Some(neighbors) = connections.get(current) {
//         // 4. Recurse
//         for neighbor in neighbors {
//             if node_to_end.contains_key(neighbor) {
//                 paths_found += node_to_end.get(neighbor).unwrap();
//             } else {
//                 let paths = dfs_constrained(
//                     connections, 
//                     neighbor, 
//                     end,
//                     visited, 
//                     node_to_end,
//                     required, 
//                     found_count
//                 );
//                 node_to_end.insert(neighbor.clone(), paths);
//                 paths_found += paths;
//             }
//         }
//     }

//     if is_requirement {
//         *found_count -= 1;
//     }
//     visited.pop();

//     paths_found
// }

// fn main() {
//     let connections = parse_input("input.txt".into());

//     let must_visit = [].into();
    
//     let paths = [("svr", "fft"), ("fft", "dac"), ("dac", "out")];
//     let mut total_paths = 1;
//     for (start, end) in paths {
//         let mut node_to_end: HashMap<String, usize> = HashMap::new();
//         let start_node = start.to_string();
//         let end_node = end.to_string();
//         let mut visited_path = Vec::new();
//         let mut found_count = 0;

//         println!("Searching for paths...");
//         total_paths *= dfs_constrained(
//             &connections, 
//             &start_node, 
//             &end_node, 
//             &mut visited_path,
//             &mut node_to_end,
//             &must_visit, 
//             &mut found_count
//         );
//     }
    


//     println!("P2: {}", total_paths);
// }