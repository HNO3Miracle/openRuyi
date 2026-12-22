# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

# The revision that V8 15.2 pins as gn_version in its DEPS file.
%global git_commit 641ace93dd9560e75e7add0d08f77b446fbb3b78
# Number of commits since the initial-commit tag. Upstream uses it as the
# version number, and projects compare it with "gn --version". Get it with:
#   git describe %%{git_commit} --match initial-commit
%global commit_position 2486

Name:           gn
Version:        0+git20261222.641ace9
Release:        %autorelease
Summary:        Meta-build system that generates build files for Ninja
# src/base/third_party/icu is under the ICU and Unicode terms.
License:        BSD-3-Clause AND ICU AND Unicode-DFS-2016
URL:            https://gn.googlesource.com/gn
VCS:            git:https://gn.googlesource.com/gn
#!RemoteAsset:  git+https://gn.googlesource.com/gn#%{git_commit}
#!CreateArchive
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  python3

%description
GN is a meta-build system that generates build files for Ninja. It is used by
Chromium, V8, and related projects.

%prep
%autosetup
# -Wno-format conflicts with -Werror=format-security in the distribution flags.
sed -i "/'-Wno-format',/d" build/gen.py

%build
export CXX=g++ AR=gcc-ar
export CXXFLAGS="%{optflags}"
export LDFLAGS="%{build_ldflags}"
# The source archive has no git history, so write the version header here.
python3 build/gen.py \
  --allow-warnings \
  --no-last-commit-position \
  --no-static-libstdc++ \
  --no-strip
cat > out/last_commit_position.h <<'HEADER'
#ifndef OUT_LAST_COMMIT_POSITION_H_
#define OUT_LAST_COMMIT_POSITION_H_

#define LAST_COMMIT_POSITION_NUM %{commit_position}
#define LAST_COMMIT_POSITION "%{commit_position} (%{sub %{git_commit} 1 12})"

#endif  // OUT_LAST_COMMIT_POSITION_H_
HEADER
ninja -C out %{?_smp_mflags} -v gn gn_unittests

%install
install -D -p -m 0755 out/gn %{buildroot}%{_bindir}/gn
cp -p src/base/third_party/icu/LICENSE LICENSE.icu

%check
out/gn_unittests
%{buildroot}%{_bindir}/gn --version | grep -F '%{commit_position} ('

%files
%doc AUTHORS README.md docs examples
%license LICENSE LICENSE.icu
%{_bindir}/gn

%changelog
%autochangelog
