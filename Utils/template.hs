module Main where

main :: IO ()
main = do
  s <- readFile "input.txt"
  let l = lines s