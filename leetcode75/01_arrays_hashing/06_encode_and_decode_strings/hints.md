# Hints: 06. Encode and Decode Strings

Open one at a time (click in Markdown preview, or `./lc hint 6`).

<details>
<summary>Hint 1</summary>

Joining with a separator (say `","`) breaks as soon as a string contains that separator, and every
character can appear in the data. So the decoder cannot find boundaries by *searching* for a
special character. What else could tell it where one string ends and the next begins?

</details>

<details>
<summary>Hint 2</summary>

Tell the decoder how long each string is **before** it reads the string. If it knows the next
string has 4 characters, it takes exactly 4 and never has to interpret them. This is called
length-prefix framing, and it is how most network protocols work.

</details>

<details>
<summary>Hint 3</summary>

Encode each string as `<length>` + `#` + `<the string>` and concatenate: `["neet", "c#de"]` becomes
`"4#neet4#c#de"`. To decode, keep a position `i`: read digits up to the next `#` to get the length,
take that many characters after the `#`, move `i` past them, repeat until the end. The `#` only
marks the end of the number, so a `#` inside the data is harmless.

</details>
