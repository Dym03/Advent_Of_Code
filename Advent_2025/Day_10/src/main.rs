use z3::{Optimize, ast::Int};
fn main() {
	let opt = Optimize::new();

	let c1 = Int::new_const("c1");
	let c5 = Int::new_const("c5");
	let c10 = Int::new_const("c10");

	let total = (&c1 * 1) + (&c5 * 5) + (&c10 * 10);
	let count = &c1 + &c5 + &c10;

	opt.assert(&total.eq(37));
	opt.minimize(&count);

	println!("{opt:?}");

	if let z3::SatResult::Sat = opt.check(&[]) {
		let model = opt.get_model().unwrap();
		let c1 = model.eval(&c1, true).unwrap();
		let c5 = model.eval(&c5, true).unwrap();
		let c10 = model.eval(&c10, true).unwrap();

		println!("; c1: {c1:?}, c5: {c5:?}, c10: {c10:?}");
	} else {
		println!("; woe for us");
	}
}
