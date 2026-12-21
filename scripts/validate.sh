#!/bin/sh
# Read-only validation. Configuration is data, never sourced or evaluated.
set -eu
for tool in git awk; do
  command -v "$tool" >/dev/null 2>&1 || { echo "Missing required optional-validator tool: $tool" >&2; exit 2; }
done
usage() { echo 'usage: validate.sh commit MESSAGE_FILE [CONFIG] | branch NAME [CONFIG]' >&2; exit 2; }
[ "$#" -ge 2 ] && [ "$#" -le 3 ] || usage
GCV_MODE=$1
case "$GCV_MODE" in commit|branch) ;; *) usage ;; esac
GCV_INPUT=$2
if [ "$GCV_MODE" = commit ]; then [ -f "$GCV_INPUT" ] && [ -r "$GCV_INPUT" ] || { echo 'Cannot read message file' >&2; exit 2; }; fi
if [ "$#" -eq 3 ]; then
  [ -f "$3" ] && [ -r "$3" ] || { echo 'Cannot read configuration' >&2; exit 2; }
  GCV_CONFIG=$3
else
  root=$(git rev-parse --show-toplevel 2>/dev/null || :)
  GCV_CONFIG=${root:+$root/GIT-CONVENTIONS.md}
  if [ -e "$GCV_CONFIG" ] || [ -L "$GCV_CONFIG" ]; then
    [ -f "$GCV_CONFIG" ] && [ -r "$GCV_CONFIG" ] || { echo 'Configuration must be a readable regular file' >&2; exit 2; }
  else
    GCV_CONFIG=
  fi
fi
export GCV_MODE GCV_INPUT GCV_CONFIG
LC_ALL=C
export LC_ALL
# Inputs are explicit files/environment values; never read inherited stdin.
# A result record distinguishes intentional outcomes from every nonzero awk failure.
if diagnostics=$(awk '
function fail(s) { result=2; print "Validation error: " s; exit }
function bad(s) { result=1; print "Invalid: " s; exit }
function full(s,r) { return match(s,r)==1 && RLENGTH==length(s) }
function regex_error(key) { fail("invalid or unsupported regular expression in " key) }
# Inspect literal characters only; never compile config until this check passes.
# This deliberately excludes undefined/implementation-specific ERE constructs.
function check_regex(r,key,    i,ch,j,k,depth,atom,endpos,token,bounds,lo,hi,parts,probe,previous,range_start) {
 depth=0; atom=0
 for (i=1; i<=length(r); i++) {
  ch=substr(r,i,1)
  if (ch=="\\") {
   i++
   ch=substr(r,i,1)
   if (ch=="" || !index("\\.^$[]()|*+?{}/",ch)) regex_error(key)
   atom=1
  } else if (ch=="[") {
   j=i+1
   if (substr(r,j,1)=="^") j++
   previous=""; range_start=j
   if (substr(r,j,1)=="]") { previous="]"; j++ }
   for (; j<=length(r) && substr(r,j,1)!="]"; j++) {
    token=substr(r,j,2)
    if (substr(r,j,1)=="\\" || token=="[." || token=="[=") regex_error(key)
    if (substr(r,j,1)=="-" && j>range_start && substr(r,j+1,1)!="]") {
     if (previous=="" || substr(r,j+1,1)=="[" || previous>substr(r,j+1,1)) regex_error(key)
     previous=""; j++; continue
    }
    if (token=="[:") {
     endpos=index(substr(r,j+2),":]")
     if (!endpos) regex_error(key)
     token=substr(r,j+2,endpos-1)
     if (token !~ /^(alnum|alpha|blank|cntrl|digit|graph|lower|print|punct|space|upper|xdigit)$/) regex_error(key)
     j+=endpos+2; previous=""
    } else {
     previous=substr(r,j,1)
    }
   }
   if (j>length(r)) regex_error(key)
   i=j; atom=1
  } else if (ch=="(") {
   depth++; atom=0
  } else if (ch==")") {
   if (!depth || !atom) regex_error(key)
   depth--; atom=1
  } else if (ch=="|") {
   if (!atom) regex_error(key)
   atom=0
  } else if (ch=="^") {
   if (atom) regex_error(key)
   atom=2
  } else if (ch=="$") {
   token=substr(r,i+1,1)
   if (token!="" && token!=")" && token!="|") regex_error(key)
   atom=2
  } else if (ch=="*" || ch=="+" || ch=="?") {
   if (atom!=1) regex_error(key)
   atom=2
  } else if (ch=="{") {
   if (atom!=1) regex_error(key)
   endpos=index(substr(r,i+1),"}")
   if (!endpos) regex_error(key)
   bounds=substr(r,i+1,endpos-1)
   if (bounds !~ /^[0-9]+(,[0-9]*)?$/) regex_error(key)
   k=split(bounds,parts,","); lo=parts[1]+0; hi=(k==1 ? lo : parts[2]+0)
   if (lo>255 || (parts[2]!="" && (hi<lo || hi>255))) regex_error(key)
   # Older mawk accepts interval notation as literals instead of implementing it.
   probe="a{2}"
   if (!full("aa",probe)) fail("interval expressions unsupported by this awk in " key)
   i+=endpos; atom=2
  } else if (ch=="}" || ch=="]") {
   regex_error(key)
  } else {
   atom=1
  }
 }
 if (depth || !atom) regex_error(key)
 # Compile every configured regex eagerly, even in an unused mode or exception.
 # Invalid ranges and remaining native compiler failures are normalized by sh.
 probe=full("",r)
}
BEGIN {
 c["commit_format"]="conventional"
 c["types"]="feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert"
 c["scope"]="required"
 c["description_regex"]="[a-z][^A-Z]*"
 c["subject_limit"]="72"
 c["length_policy"]="warn"
 c["generated_messages"]="allow"
 c["branch_regex"]="(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)/[a-z0-9]+(-[a-z0-9]+)*"
 c["commit_subject_regex"]=""
 path=ENVIRON["GCV_CONFIG"]
 if (path!="") {
  while ((read_status=(getline line < path))>0) {
   sub(/\r$/, "", line)
   if (line=="```git-conventions") { if (seen++) fail("multiple settings blocks"); inside=1; continue }
   if (inside && line=="```") { inside=0; continue }
   if (!inside) continue
   if (line ~ /^[ \t]*($|#)/) continue
   pos=index(line,"=")
   if (!pos) fail("expected key=value")
   key=substr(line,1,pos-1); value=substr(line,pos+1)
   if (!(key in c)) fail("unsupported setting " key)
   if (used[key]++) fail("duplicate setting " key)
   if (value=="") fail("empty setting " key)
   c[key]=value
  }
  close(path)
  if (read_status<0) fail("cannot read settings")
  if (inside) fail("unterminated settings block")
  if (!seen) fail("configuration has no supported settings block; use semantic review or add an approved block")
 } else print "Using skill defaults; documented project rules still require review"
 if (c["commit_format"]!="conventional" && c["commit_format"]!="regex") fail("unsupported commit_format")
 if (c["scope"]!="required" && c["scope"]!="optional") fail("unsupported scope")
 if (c["length_policy"]!="warn" && c["length_policy"]!="error" && c["length_policy"]!="off") fail("unsupported length_policy")
 if (c["generated_messages"]!="allow" && c["generated_messages"]!="validate" && c["generated_messages"]!="reject") fail("unsupported generated_messages")
 if (c["subject_limit"] !~ /^[1-9][0-9]*$/) fail("subject_limit must be a positive integer")
 if (c["commit_format"]=="regex" && c["commit_subject_regex"]=="") fail("regex format requires commit_subject_regex")
 for (key in c) {
  if (key=="types" || key=="description_regex" || key=="branch_regex" || (key=="commit_subject_regex" && c[key]!="")) check_regex(c[key],key)
 }
 if (ENVIRON["GCV_MODE"]=="branch") {
  if (!full(ENVIRON["GCV_INPUT"],c["branch_regex"])) bad("branch does not match configured pattern")
  exit
 }
 if ((getline subject < ENVIRON["GCV_INPUT"])<=0) bad("empty message")
 close(ENVIRON["GCV_INPUT"])
 sub(/\r$/, "", subject)
 if (subject ~ /^(Merge |Revert ".*"$|fixup! |squash! |amend! )/) {
  if (c["generated_messages"]=="reject") bad("generated message disallowed")
  if (c["generated_messages"]=="allow") { print "Generated-message exception; semantic review skipped"; exit }
  sub(/^(fixup! |squash! |amend! )/, "", subject)
 }
 if (length(subject)>(c["subject_limit"]+0) && c["length_policy"]!="off") {
  if (c["length_policy"]=="error") bad("subject exceeds configured limit")
  print "Warning: subject exceeds recommended length"
 }
 if (c["commit_format"]=="regex") {
  if (!full(subject,c["commit_subject_regex"])) bad("subject does not match configured pattern")
  exit
 }
 colon=index(subject,": ")
 if (!colon) bad("expected header: description")
 header=substr(subject,1,colon-1); desc=substr(subject,colon+2)
 sub(/!$/, "", header)
 type=header; sub(/\(.*/, "", type)
 if (!full(type,c["types"])) bad("unsupported type")
 if (header!=type && !full(substr(header,length(type)+1),"\\([^()[:space:]]+\\)")) bad("invalid scope syntax")
 if (c["scope"]=="required" && header==type) bad("scope required")
 if (desc=="" || desc ~ /[[:space:].]$/) bad("empty description or trailing whitespace/period")
 if (!full(desc,c["description_regex"])) bad("description does not match configured pattern")
 # BEGIN+END programs otherwise enter implicit input processing after success.
 exit
}
END { print "GCV_RESULT=" (result+0) }
' </dev/null 2>&1); then
  result_line=${diagnostics##*'
'}
  case "$result_line" in
    GCV_RESULT=0|GCV_RESULT=1|GCV_RESULT=2) ;;
    *) echo 'Validation error: awk returned no valid result' >&2; exit 2 ;;
  esac
  diagnostics=${diagnostics%"$result_line"}
  if [ -n "$diagnostics" ]; then printf '%s' "$diagnostics" >&2; fi
  result_code=${result_line#GCV_RESULT=}
  [ "$result_code" -eq 0 ] || exit "$result_code"
else
  echo 'Validation error: awk could not process configuration or input (invalid/unsupported regex or tool failure)' >&2
  exit 2
fi
if [ "$GCV_MODE" = branch ]; then
  [ "${GCV_INPUT#-}" = "$GCV_INPUT" ] && git check-ref-format "refs/heads/$GCV_INPUT" >/dev/null 2>&1 && git check-ref-format --branch "$GCV_INPUT" >/dev/null 2>&1 || { echo 'Invalid Git branch reference' >&2; exit 1; }
  if git rev-parse --git-dir >/dev/null 2>&1; then
    refs=$(git for-each-ref --format='%(refname)' refs/heads refs/remotes) || { echo 'Cannot inspect repository refs' >&2; exit 2; }
    if conflict_result=$(printf '%s\n' "$refs" | awk '
      { sub(/^refs\/heads\//, ""); sub(/^refs\/remotes\/[^\/]+\//, ""); n=ENVIRON["GCV_INPUT"]; if ($0==n || index($0,n "/")==1 || index(n,$0 "/")==1) found=1 }
      END { print (found ? "conflict" : "clear") }' 2>/dev/null); then
      case "$conflict_result" in
        conflict) echo 'Branch conflicts with an existing local or cached remote reference' >&2; exit 1 ;;
        clear) ;;
        *) echo 'Cannot check branch conflicts' >&2; exit 2 ;;
      esac
    else
      echo 'Cannot check branch conflicts' >&2; exit 2
    fi
  else
    echo 'No repository: branch conflict check unavailable' >&2
  fi
fi
