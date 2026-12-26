from fasSortedAlphabetically import fasSortedAlphabetically;

def fTestSortedAlphabetically():
  asInput = ["zebra", "Apple", "apple", "Banana"];
  assert fasSortedAlphabetically(asInput) == ["Apple", "apple", "Banana", "zebra"];
  assert asInput == ["zebra", "Apple", "apple", "Banana"];
  assert fasSortedAlphabetically([]) == [];
  assert fasSortedAlphabetically([2, "10", 1]) == [1, "10", 2];
