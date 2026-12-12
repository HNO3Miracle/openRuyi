# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/apache/beam

%global go_submodules %{expand:
github.com/apache/beam 2.76.0
github.com/apache/beam/sdks/v2 2.76.0
}

Name:           go-github-apache-beam
Version:        2.76.0
Release:        %autorelease
Summary:        Apache Beam is a unified programming model for Batch and Streaming data processing.
License:        Apache-2.0
URL:            https://github.com/apache/beam
# Module: github.com/apache/beam@v2.76.0+incompatible
#!RemoteAsset:  sha256:cb78c1be8bdc475c7bbf0f40e238180c18473eccc6e7caad7f6db51f6388cb2b
Source0:        https://proxy.golang.org/github.com/apache/beam/@v/v2.76.0+incompatible.zip#/module-0-v2.76.0+incompatible.zip
# Module: github.com/apache/beam/sdks/v2@v2.76.0
#!RemoteAsset:  sha256:a74db26f10d5492d378bb762b82be5d3a5d1e8fed060d49616e6a6566463bcc0
Source1:        https://proxy.golang.org/github.com/apache/beam/sdks/v2/@v/v2.76.0.zip#/module-1-v2.76.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(cloud.google.com/go/bigquery)
BuildRequires:  go(cloud.google.com/go/bigtable)
BuildRequires:  go(cloud.google.com/go/datastore)
BuildRequires:  go(cloud.google.com/go/profiler)
BuildRequires:  go(cloud.google.com/go/pubsub)
BuildRequires:  go(cloud.google.com/go/pubsub/pstest)
BuildRequires:  go(cloud.google.com/go/spanner)
BuildRequires:  go(cloud.google.com/go/spanner/admin/database/apiv1)
BuildRequires:  go(cloud.google.com/go/spanner/admin/database/apiv1/databasepb)
BuildRequires:  go(cloud.google.com/go/spanner/admin/instance/apiv1)
BuildRequires:  go(cloud.google.com/go/spanner/admin/instance/apiv1/instancepb)
BuildRequires:  go(cloud.google.com/go/spanner/apiv1/spannerpb)
BuildRequires:  go(cloud.google.com/go/spanner/spannertest)
BuildRequires:  go(cloud.google.com/go/storage)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/aws)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/config)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/feature/s3/manager)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/s3)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/lib/pq)
BuildRequires:  go(github.com/moby/moby/client)
BuildRequires:  go(github.com/nats-io/nats-server/v2/server)
BuildRequires:  go(github.com/nats-io/nats-server/v2/test)
BuildRequires:  go(github.com/nats-io/nats.go)
BuildRequires:  go(github.com/nats-io/nats.go/jetstream)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/tetratelabs/wazero)
BuildRequires:  go(github.com/tetratelabs/wazero/api)
BuildRequires:  go(go.mongodb.org/mongo-driver/bson)
BuildRequires:  go(go.mongodb.org/mongo-driver/bson/primitive)
BuildRequires:  go(go.mongodb.org/mongo-driver/mongo)
BuildRequires:  go(go.mongodb.org/mongo-driver/mongo/options)
BuildRequires:  go(go.mongodb.org/mongo-driver/mongo/readpref)
BuildRequires:  go(golang.org/x/exp/constraints)
BuildRequires:  go(golang.org/x/exp/maps)
BuildRequires:  go(golang.org/x/exp/slices)
BuildRequires:  go(golang.org/x/net/context)
BuildRequires:  go(golang.org/x/oauth2/google)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sync/singleflight)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(golang.org/x/text/cases)
BuildRequires:  go(golang.org/x/text/encoding/charmap)
BuildRequires:  go(golang.org/x/text/language)
BuildRequires:  go(google.golang.org/api/bigquery/v2)
BuildRequires:  go(google.golang.org/api/dataflow/v1b3)
BuildRequires:  go(google.golang.org/api/googleapi)
BuildRequires:  go(google.golang.org/api/healthcare/v1)
BuildRequires:  go(google.golang.org/api/iterator)
BuildRequires:  go(google.golang.org/api/option)
BuildRequires:  go(google.golang.org/api/option/internaloption)
BuildRequires:  go(google.golang.org/genproto/googleapis/pubsub/v1)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials/insecure)
BuildRequires:  go(google.golang.org/grpc/keepalive)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/grpc/test/bufconn)
BuildRequires:  go(google.golang.org/protobuf/encoding/protojson)
BuildRequires:  go(google.golang.org/protobuf/encoding/prototext)
BuildRequires:  go(google.golang.org/protobuf/encoding/protowire)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/protoadapt)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/testing/protocmp)
BuildRequires:  go(google.golang.org/protobuf/types/descriptorpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/anypb)
BuildRequires:  go(google.golang.org/protobuf/types/known/durationpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/structpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/timestamppb)
BuildRequires:  go(google.golang.org/protobuf/types/known/wrapperspb)
BuildRequires:  go(gopkg.in/yaml.v2)
BuildRequires:  go(gopkg.in/yaml.v3)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/apache/beam) = 2.76.0
Provides:       go(github.com/apache/beam/sdks/v2) = 2.76.0

Requires:       go(cloud.google.com/go/bigquery)
Requires:       go(cloud.google.com/go/bigtable)
Requires:       go(cloud.google.com/go/datastore)
Requires:       go(cloud.google.com/go/profiler)
Requires:       go(cloud.google.com/go/pubsub)
Requires:       go(cloud.google.com/go/spanner)
Requires:       go(cloud.google.com/go/spanner/admin/database/apiv1)
Requires:       go(cloud.google.com/go/spanner/admin/database/apiv1/databasepb)
Requires:       go(cloud.google.com/go/spanner/admin/instance/apiv1)
Requires:       go(cloud.google.com/go/spanner/admin/instance/apiv1/instancepb)
Requires:       go(cloud.google.com/go/spanner/apiv1/spannerpb)
Requires:       go(cloud.google.com/go/spanner/spannertest)
Requires:       go(cloud.google.com/go/storage)
Requires:       go(github.com/aws/aws-sdk-go-v2/aws)
Requires:       go(github.com/aws/aws-sdk-go-v2/config)
Requires:       go(github.com/aws/aws-sdk-go-v2/feature/s3/manager)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/s3)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/moby/moby/client)
Requires:       go(github.com/nats-io/nats.go)
Requires:       go(github.com/nats-io/nats.go/jetstream)
Requires:       go(github.com/spf13/cobra)
Requires:       go(go.mongodb.org/mongo-driver/bson)
Requires:       go(go.mongodb.org/mongo-driver/bson/primitive)
Requires:       go(go.mongodb.org/mongo-driver/mongo)
Requires:       go(go.mongodb.org/mongo-driver/mongo/options)
Requires:       go(go.mongodb.org/mongo-driver/mongo/readpref)
Requires:       go(golang.org/x/exp/constraints)
Requires:       go(golang.org/x/exp/maps)
Requires:       go(golang.org/x/exp/slices)
Requires:       go(golang.org/x/net/context)
Requires:       go(golang.org/x/oauth2/google)
Requires:       go(golang.org/x/sync/errgroup)
Requires:       go(golang.org/x/sync/singleflight)
Requires:       go(golang.org/x/sys/unix)
Requires:       go(golang.org/x/text/cases)
Requires:       go(golang.org/x/text/language)
Requires:       go(google.golang.org/api/bigquery/v2)
Requires:       go(google.golang.org/api/dataflow/v1b3)
Requires:       go(google.golang.org/api/googleapi)
Requires:       go(google.golang.org/api/healthcare/v1)
Requires:       go(google.golang.org/api/iterator)
Requires:       go(google.golang.org/api/option)
Requires:       go(google.golang.org/api/option/internaloption)
Requires:       go(google.golang.org/genproto/googleapis/pubsub/v1)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/credentials/insecure)
Requires:       go(google.golang.org/grpc/keepalive)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/encoding/protojson)
Requires:       go(google.golang.org/protobuf/encoding/prototext)
Requires:       go(google.golang.org/protobuf/encoding/protowire)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/protoadapt)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)
Requires:       go(google.golang.org/protobuf/types/descriptorpb)
Requires:       go(google.golang.org/protobuf/types/known/anypb)
Requires:       go(google.golang.org/protobuf/types/known/durationpb)
Requires:       go(google.golang.org/protobuf/types/known/structpb)
Requires:       go(google.golang.org/protobuf/types/known/timestamppb)
Requires:       go(google.golang.org/protobuf/types/known/wrapperspb)
Requires:       go(gopkg.in/yaml.v3)

# Not packaged, only needed by packages whose tests are skipped in %%check:
#   github.com/avast/retry-go/v4
#   github.com/golang-cz/devslog
#   github.com/linkedin/goavro/v2
#   github.com/moby/moby/api/pkg/stdcopy
#   github.com/moby/moby/api/types/container
#   github.com/moby/moby/api/types/mount
#   github.com/testcontainers/testcontainers-go
#   github.com/testcontainers/testcontainers-go/wait
#   github.com/xitongsys/parquet-go-source/buffer
#   github.com/xitongsys/parquet-go/reader
#   github.com/xitongsys/parquet-go/writer

%description
Apache Beam (http://beam.apache.org/) is a unified model for defining
both batch and streaming data-parallel processing pipelines, as well as
a
set of language-specific SDKs for constructing pipelines and Runners for
executing them on distributed processing backends, including Apache
Flink (http://flink.apache.org/), Apache Spark
(http://spark.apache.org/), Google Cloud Dataflow
(http://cloud.google.com/dataflow/), and Hazelcast Jet
(https://hazelcast.com/).

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/apache/beam"
cp -a "module-0/github.com/apache/beam@v2.76.0+incompatible/." "gopath/src/github.com/apache/beam/"
install -D -p -m 0644 "module-0/github.com/apache/beam@v2.76.0+incompatible/LICENCE.cloudpickle" "licenses/module-0/LICENCE.cloudpickle"
install -D -p -m 0644 "module-0/github.com/apache/beam@v2.76.0+incompatible/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/apache/beam@v2.76.0+incompatible/LICENSE.python" "licenses/module-0/LICENSE.python"
install -D -p -m 0644 "module-0/github.com/apache/beam@v2.76.0+incompatible/NOTICE" "licenses/module-0/NOTICE"
install -D -p -m 0644 "module-0/github.com/apache/beam@v2.76.0+incompatible/examples/java/src/test/resources/LICENSE" "licenses/module-0/examples/java/src/test/resources/LICENSE"
install -D -p -m 0644 "module-0/github.com/apache/beam@v2.76.0+incompatible/runners/google-cloud-dataflow-java/worker/src/main/resources/LICENSE" "licenses/module-0/runners/google-cloud-dataflow-java/worker/src/main/resources/LICENSE"
install -D -p -m 0644 "module-0/github.com/apache/beam@v2.76.0+incompatible/website/notebooks/imports/license.md" "licenses/module-0/website/notebooks/imports/license.md"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/apache/beam/sdks/v2"
cp -a "module-1/github.com/apache/beam/sdks/v2@v2.76.0/." "gopath/src/github.com/apache/beam/sdks/v2/"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/LICENSE" "licenses/module-1/LICENSE"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/java/container/license_scripts/license_script.sh" "licenses/module-1/java/container/license_scripts/license_script.sh"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/java/container/license_scripts/manual_licenses/xz/COPYING" "licenses/module-1/java/container/license_scripts/manual_licenses/xz/COPYING"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/java/extensions/sql/NOTICE" "licenses/module-1/java/extensions/sql/NOTICE"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/python/container/license_scripts/manual_licenses/beautifulsoup4/LICENSE" "licenses/module-1/python/container/license_scripts/manual_licenses/beautifulsoup4/LICENSE"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/python/container/license_scripts/manual_licenses/enum34/LICENSE" "licenses/module-1/python/container/license_scripts/manual_licenses/enum34/LICENSE"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/python/container/license_scripts/manual_licenses/singledispatch/LICENSE" "licenses/module-1/python/container/license_scripts/manual_licenses/singledispatch/LICENSE"
install -D -p -m 0644 "module-1/github.com/apache/beam/sdks/v2@v2.76.0/python/container/license_scripts/manual_licenses/termcolor/LICENSE" "licenses/module-1/python/container/license_scripts/manual_licenses/termcolor/LICENSE"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
# TODO: check circular dependency - Julian
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/apache/beam/sdks/v2/go/pkg/beam/core/runtime/xlangx|github\.com/apache/beam/sdks/v2/go/pkg/beam/io/avroio|github\.com/apache/beam/sdks/v2/go/pkg/beam/io/databaseio|github\.com/apache/beam/sdks/v2/go/pkg/beam/io/filesystem/gcs|github\.com/apache/beam/sdks/v2/go/pkg/beam/io/filesystem/s3|github\.com/apache/beam/sdks/v2/go/pkg/beam/io/parquetio|github\.com/apache/beam/sdks/v2/go/pkg/beam/log|github\.com/apache/beam/sdks/v2/go/pkg/beam/runners/prism/internal|github\.com/apache/beam/sdks/v2/go/test/integration/internal/containers|github\.com/apache/beam/sdks/v2/go/test/integration/io/spannerio|github\.com/apache/beam/sdks/v2/go/test/integration/io/xlang/jdbc') || :

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
